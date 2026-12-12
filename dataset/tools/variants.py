#!/usr/bin/env python3
"""Robustness variants: copies of release records changed by one kind of exact edit, made in code rather
than by a model, so that the Layer 1 redactor can be scored on input the generators never write
(GENERATION_GUIDELINE.md §12).

    python3 dataset/tools/variants.py glue OUT.jsonl [--from=RELEASE.jsonl] [--splits=dev,test,test_ood]
    python3 dataset/tools/variants.py check OUT.jsonl [--from=RELEASE.jsonl] [--verbose]

glue   Writes OUT. For every record typed in a chat register or a chat format, a copy in which each
       identifier that comes right after its own context keyword is glued to that keyword: the separator
       between them is removed, as people do when they type fast ("SĐT: 0912 457 386" becomes
       "SĐT0912 457 386", "stk 1903 6688 1234" becomes "stk1903 6688 1234"). A regex that wants a word
       boundary before the value no longer sees one. Records with no such identifier get no copy.
check  Validates OUT with the record validators, against the personas and value packs of every plan, and
       proves that every copy gives back its source exactly when its separators are put back.

The source records are the release records on disk (`fill_plan.release_units`: every generated card of
the seed, fill and top-up plans, with its split), or the records of --from once the release file is
built (§10.7 of WAVE_PLAN.md). A copy keeps its source's split, persona, provenance and spans. Its id is
the source id plus "-glue", and `variant` names the source and lists each glued span, its keyword and the
separator removed. A glued span keeps its source `ctx`: the keyword is still beside the value, only the
space between them has gone.

Glued are the regex labels whose value starts with a digit or "+" (not EMAIL, whose local part the
keyword would join), in every form but split, and only after a keyword of the span's own label or alt
label from formats.json that is an abbreviation: one token of at most six characters ending in a letter,
not an ordinary word (sđt, sn, ns, cccd, cmnd, stk, mst, bks, dob, ip, zalo, a bank's short name; not
"số điện thoại", "số" or "xe"). The records are those with register chat or teencode_heavy, or format
chat_turn, multi_turn or sms_zalo; formal documents are left alone.

Standard library only. The output is the same on every run.
"""
import copy
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fill_plan as FP  # noqa: E402
import vipii as V  # noqa: E402

DS = Path(__file__).resolve().parents[1]
PLANS = [DS / "seed", DS / "seed" / "astra", DS / "fill", DS / "topup"]
SPLITS = ("dev", "test", "test_ood")
CHAT_REGISTERS = {"chat", "teencode_heavy"}
CHAT_FMTS = {"chat_turn", "multi_turn", "sms_zalo"}
GLUE_LABELS = {l for l in V.CTX_KW if l != "EMAIL"}
SEPARATOR = re.compile(r"[ \t ]*[:：\-–=]?[ \t ]*\Z")  # what may stand between keyword and value
KEYWORD_REACH = 40  # characters before the separator searched for the keyword
# People glue a value to an abbreviation (sđt0912…, ns14/05/1994, cmnd0178…, stk1903…), not to a phrase
# ("số điện thoại0771…") or an ordinary word. A keyword is glued only if it is one token of at most
# GLUE_MAX_CHARS characters and not one of these words, folded.
GLUE_MAX_CHARS = 6
PLAIN_WORDS = {"so", "xe", "bien", "the", "goi", "alo", "from", "nhan", "thue", "plate", "to", "la", "ma"}


def lowered(s: str) -> str:
    """Lowercase, one character for one, as vipii.ctx_text does, so offsets still hold."""
    return "".join(c.lower() if len(c.lower()) == 1 else c for c in s)


def keyword_before(text: str, end: int, labels: list[str]) -> str | None:
    """The context keyword of one of `labels` that ends exactly at `end`, as written, or None."""
    lo = max(0, end - KEYWORD_REACH)
    chunk = text[lo:end]
    texts = (V.fold_same_length(chunk), lowered(chunk))
    for label in labels:
        for level in ("strong", "weak"):
            for rx, t in zip(V.CTX_KW[label][level], texts):
                if rx is None:
                    continue
                for m in rx.finditer(t):
                    if m.end() == len(t):
                        return chunk[m.start():]
    return None


def glueable(kw: str) -> bool:
    return not re.search(r"\s", kw) and len(kw) <= GLUE_MAX_CHARS and V.fold(kw) not in PLAIN_WORDS


def chat_typed(rec: dict) -> bool:
    return rec["axes"]["register"] in CHAT_REGISTERS or rec["axes"]["fmt"] in CHAT_FMTS


def glue(rec: dict, split: str | None) -> dict | None:
    """The glued copy of `rec`, or None when no identifier in it qualifies."""
    if not chat_typed(rec):
        return None
    text = rec["text"]
    items = rec["spans"] + rec.get("negatives", []) + rec.get("secrets", [])
    taken = [False] * len(text)
    for it in items:
        taken[it["start"]:it["end"]] = [True] * (it["end"] - it["start"])
    cuts, glued = [], []
    for s in sorted(rec["spans"], key=lambda s: s["start"]):
        labels = [l for l in [s["label"], *s.get("alt_labels", [])] if l in GLUE_LABELS]
        if not labels or s["form"] == "split" or not re.match(r"[+\d]", s["text"]):
            continue
        sep = SEPARATOR.search(text, 0, s["start"])
        a, b = sep.start(), s["start"]
        if a == b or any(taken[a:b]):
            continue
        kw = keyword_before(text, a, labels)
        if not kw or not kw[-1].isalpha() or not glueable(kw):
            continue
        cuts.append((a, b))
        glued.append((s, kw, text[a:b]))
    if not cuts:
        return None

    def shift(p: int) -> int:
        return p - sum(b - a for a, b in cuts if b <= p)

    pieces, pos = [], 0
    for a, b in cuts:
        pieces.append(text[pos:a])
        pos = b
    pieces.append(text[pos:])
    out = copy.deepcopy(rec)
    out["id"] = rec["id"] + "-glue"
    out["text"] = "".join(pieces)
    for group in ("spans", "negatives", "secrets"):
        for it in out.get(group, []):
            it["start"], it["end"] = shift(it["start"]), shift(it["end"])
    out["review"] = {"status": "pending"}
    out["split"] = split if split is not None else rec.get("split")
    out["variant"] = {"of": rec["id"], "kind": "glue", "edits": [
        {"start": shift(s["start"]), "end": shift(s["end"]), "label": s["label"], "keyword": kw, "removed": removed}
        for s, kw, removed in glued]}
    return out


def unglue(var: dict) -> dict:
    """Puts back the separators a glue copy removed: the source record, without its review or split."""
    text, inserts = var["text"], [(e["start"], e["removed"]) for e in var["variant"]["edits"]]

    def shift(p: int) -> int:  # a value's own start moves with it, so its separator lands before it
        return p + sum(len(r) for at, r in inserts if at <= p)

    pieces, pos = [], 0
    for at, removed in sorted(inserts):
        pieces += [text[pos:at], removed]
        pos = at
    pieces.append(text[pos:])
    out = copy.deepcopy(var)
    out["id"] = var["variant"]["of"]
    out["text"] = "".join(pieces)
    for group in ("spans", "negatives", "secrets"):
        for it in out.get(group, []):
            it["start"], it["end"] = shift(it["start"]), shift(it["start"]) + (it["end"] - it["start"])
    del out["variant"]
    return out


def same_record(a: dict, b: dict) -> bool:
    keep = lambda r: {k: v for k, v in r.items() if k not in ("review", "split")}
    return keep(a) == keep(b)


def sources(opts: dict) -> list[tuple[dict, str | None]]:
    """(record, split) for every source record, in id order."""
    if "from" in opts:
        recs = [json.loads(l) for l in Path(opts["from"]).read_text(encoding="utf-8").splitlines() if l.strip()]
        pairs = [(r, r.get("split")) for r in recs]
    else:
        pairs = [(u["record"], u["split"]) for u in FP.release_units() if u["record"] is not None]
    return sorted(pairs, key=lambda p: p[0]["id"])


def cmd_glue(out: str, opts: dict) -> int:
    splits = set(opts.get("splits", ",".join(SPLITS)).split(","))
    rows, n_src, per = [], 0, {}
    for rec, split in sources(opts):
        if split not in splits:
            continue
        n_src += 1
        var = glue(rec, split)
        if var is None:
            continue
        if not same_record(unglue(var), rec):
            sys.exit(f"{rec['id']}: the glued copy does not give back its source")
        rows.append(var)
        c = per.setdefault(split, {"records": 0, "spans": 0, "labels": {}})
        c["records"] += 1
        for e in var["variant"]["edits"]:
            c["spans"] += 1
            c["labels"][e["label"]] = c["labels"].get(e["label"], 0) + 1
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print(f"{len(rows)} glued copies of {n_src} source records written to {out}")
    for split in SPLITS:
        if split in per:
            c = per[split]
            labels = ", ".join(f"{l} {n}" for l, n in sorted(c["labels"].items(), key=lambda x: (-x[1], x[0])))
            print(f"  {split}: {c['records']} records, {c['spans']} glued spans ({labels})")
    return 0


def cmd_check(path: str, opts: dict) -> int:
    personas, packs = {}, {}
    for p in PLANS:
        personas.update({x["persona_id"]: x for x in json.loads((p / "personas.json").read_text(encoding="utf-8"))})
        packs.update(json.loads((p / "packs.json").read_text(encoding="utf-8")))
    fatal = V.validate_file(Path(path), personas, quiet="verbose" not in opts, packs=packs)
    src = {r["id"]: r for r, _ in sources(opts)}
    bad = 0
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        var = json.loads(line)
        of = var["variant"]["of"]
        if of not in src or not same_record(unglue(var), src[of]):
            bad += 1
            print(f"FAIL {var['id']}: does not give back {of}")
    print(f"rebuild: {bad} of the copies fail to give back their source")
    return 1 if fatal or bad else 0


def main(argv):
    cmd, args = (argv[1], argv[2:]) if len(argv) > 1 else ("", [])
    opts = dict((a[2:].split("=", 1) + [""])[:2] for a in args if a.startswith("--"))
    pos = [a for a in args if not a.startswith("--")]
    if set(opts) - {"from", "splits", "verbose"} or len(pos) != 1:
        sys.exit(__doc__)
    if cmd == "glue":
        sys.exit(cmd_glue(pos[0], opts))
    if cmd == "check":
        sys.exit(cmd_check(pos[0], opts))
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
