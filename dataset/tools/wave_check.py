#!/usr/bin/env python3
"""Wave checks for the seed runs in dataset/seed/WAVE_PLAN.md (§4 and §6.4).

    python3 dataset/tools/wave_check.py preflight [<first> <last> [FableYYYYMMDD]] [--plan=DIR] [--batches=PREFIX]
    python3 dataset/tools/wave_check.py check FableYYYYMMDD <first> <last> [--model=ID] [--plan=DIR] [--batches=PREFIX]
    python3 dataset/tools/wave_check.py merge FableYYYYMMDD <batch-number> <retry-round> [--plan=DIR] [--batches=PREFIX]

preflight  Seed A only. Confirms .claude/agents/fable-seed-generator.md exists and still carries the
           current rendered seed system prompt, and prints the launch prompt for each batch of a wave
           when a range is given (preflight <first> <last> [FableYYYYMMDD]).
check      Per batch in the range: schema and batch-integrity check, official `vipii.py convert`,
           official `vipii.py validate`. Prints pass counts against the batch's card count, every fatal
           line with its axis_card_id (ready to send back to the batch's subagent) and every warning
           once with its count, C05 first and grouped by case, then V20. Then the planted name
           collisions that did not reach the text, and the subagents' notes files
           (<folder>/<batch>.notes.md). Exit status 1 when any record fails.
merge      Puts the records of <folder>/retries/<batch>_r<k>.json into <folder>/<batch>.json by
           axis_card_id, keeping item order. Passing records keep their values; the file is
           re-serialized. Run `check` again afterwards.

The folder name picks the model: Fable* -> fable_NNN, claude-fable-5-2; Gemini* -> gemini_NNN,
gemini-4-neon; Astra* -> astra_NNN, gpt-6.2-astra. --model names another model of the folder's family,
such as gpt-6.3-astra for astra_fill_086 on (astra_wave.py passes it), and the model sets the effort
(EFFORT). --plan names the plan directory that holds the
batches/, cards.json, packs.json, assignments.json and personas.json of the batches: dataset/seed by
default, dataset/seed/astra for an Astra folder. In a plan whose batch files are named
<model>_fill_NNN.txt (dataset/fill), <model>_topup_NNN.txt (dataset/topup) or <model>_topup2_NNN.txt
(dataset/topup2), batch number 7 means <model>_fill_007, <model>_topup_007 or <model>_topup2_007. --batches=gemini (or fable, astra) names another model's batch
files, for a batch moved to the folder's model: `check Fable20261208 116 126 --batches=gemini` checks
Fable's outputs Fable20261208/gemini_116.json-gemini_126.json of Seed B Wave 11 (WAVE_PLAN.md §6.6). The
folder still picks the model and effort; --plan defaults to the batches' plan. Standard library only;
`jsonschema` is used for the output schema when installed.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

DS = Path(__file__).resolve().parents[1]
WS = DS.parent
VIPII = DS / "tools" / "vipii.py"
AGENT = WS / ".claude" / "agents" / "fable-seed-generator.md"
HALVES = {"fable": "claude-fable-5-2", "gemini": "gemini-4-neon", "astra": "gpt-6.2-astra"}
EFFORT = {"claude-fable-5-2": "high", "gemini-4-neon": "xhigh", "gpt-6.2-astra": "xhigh", "gpt-6.3-astra": "high"}
REC_KEYS = {"axis_card_id", "persona_id", "tagged_text", "attrs", "persona"}
ATTR_KEYS = {"ref", "form", "disclosed", "owner", "normalized"}


def half_of(folder: Path):
    for prefix, model in HALVES.items():
        if folder.name.lower().startswith(prefix):
            return prefix, model
    sys.exit(f"{folder.name}: folder name must start with Fable, Gemini or Astra")


def batch_prefix(batches, prefix: str) -> str:
    """The prefix of the batch files: --batches when a batch was moved to another model, else the folder's."""
    if batches is None:
        return prefix
    if batches not in HALVES:
        sys.exit(f"--batches={batches}: must be one of {', '.join(HALVES)}")
    return batches


def plan_dir(plan, prefix: str) -> Path:
    """The plan directory: --plan, else dataset/seed/astra for Astra and dataset/seed for the others."""
    if plan is None:
        return DS / "seed" / "astra" if prefix == "astra" else DS / "seed"
    path = Path(plan) if Path(plan).is_absolute() else WS / plan
    missing = [n for n in ("batches", "cards.json", "packs.json", "assignments.json", "personas.json")
               if not (path / n).exists()]
    if missing:
        sys.exit(f"{path}: not a plan directory, it lacks {', '.join(missing)}")
    return path


def batch_name(plan: Path, prefix: str, n) -> str:
    """fable_007 in the seed plans, fable_fill_007 or fable_topup_007 in a plan whose batch files are named
    that way."""
    for kind in ("fill", "topup", "topup2"):
        name = f"{prefix}_{kind}_{int(n):03d}"
        if (plan / "batches" / f"{name}.txt").exists():
            return name
    return f"{prefix}_{int(n):03d}"


def prompt_versions_of(plan: Path) -> Path:
    own = plan / "prompt_versions.json"
    return own if own.exists() else DS / "seed" / "prompt_versions.json"


def scenario_index() -> dict:
    """Every scenario by id: the frozen bank plus the fill scenarios, once they exist."""
    out = {}
    for name in ("scenarios.json", "scenarios_fill.json"):
        path = DS / "assets" / name
        if path.exists():
            out.update({s["id"]: s for s in json.loads(path.read_text(encoding="utf-8"))["scenarios"]})
    return out


def batch_order(plan: Path, batch: str):
    """The batch file is the authority on item order (it differs from assignments.json for fable_047/048)."""
    text = (plan / "batches" / f"{batch}.txt").read_text(encoding="utf-8")
    return re.findall(r"^### Item (\S+)", text, re.M)


def schema_errors(gen):
    try:
        import jsonschema
        schema = json.loads((DS / "schema" / "generation_output.schema.json").read_text(encoding="utf-8"))
        return [f"schema: {'/'.join(map(str, e.absolute_path))}: {e.message[:140]}"
                for e in jsonschema.Draft202012Validator(schema).iter_errors(gen)]
    except ImportError:
        pass
    if not isinstance(gen, dict) or set(gen) != {"records"} or not isinstance(gen["records"], list):
        return ['schema: top level must be {"records": [...]}']
    errs = []
    for i, r in enumerate(gen["records"]):
        if not isinstance(r, dict) or set(r) != REC_KEYS:
            errs.append(f"schema: records/{i}: keys must be exactly {sorted(REC_KEYS)}")
        elif not isinstance(r["tagged_text"], str) or not isinstance(r["attrs"], list):
            errs.append(f"schema: records/{i}: tagged_text must be a string and attrs a list")
        elif any(not isinstance(a, dict) or set(a) != ATTR_KEYS for a in r["attrs"]):
            errs.append(f"schema: records/{i}: every attrs entry needs exactly {sorted(ATTR_KEYS)}")
    return errs


def run(cmd):
    p = subprocess.run([sys.executable, str(VIPII), *map(str, cmd)], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def fold(s: str) -> str:
    """Lowercase without diacritics, so a collision word is found in a text written without marks."""
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def collisions(jsonl: Path, planted: dict):
    """Per converted record whose scenario plants a name collision (chị Hà in Hà Nội): 'kept' when the
    given name is a PERSON and the ordinary word also stands in the text outside every PERSON span,
    'no word' when the name is there without the word, 'no name' when the name itself is absent."""
    out = {}
    for line in jsonl.read_text(encoding="utf-8").splitlines():
        rec = json.loads(line)
        col = planted.get(rec["provenance"]["axis_card_id"])
        if not col:
            continue
        text, given, word = fold(rec["text"]), fold(col["given"]), fold(col["word"])
        names = [(s["start"], s["end"]) for s in rec["spans"] if s["label"] == "PERSON"]
        named = any(re.search(rf"\b{re.escape(given)}\b", text[a:b]) for a, b in names)
        free = any(not any(a < m.end() and m.start() < b for a, b in names)
                   for m in re.finditer(rf"\b{re.escape(word)}\b", text))
        out[rec["provenance"]["axis_card_id"]] = (
            "kept" if named and free else "no word" if named else "no name", f"{col['given']} / {col['word']}")
    return out


def pack_fidelity_warnings(jsonl: Path, packs: dict):
    """Audit non-C05 pack fields (DATE_OF_BIRTH, OTHER_ID, DEVICE_ID, IP_ADDRESS, ORG) against packs.json."""
    out = []
    alnum = lambda s: re.sub(r"[^0-9a-z]", "", str(s).lower())
    dig = lambda s: re.sub(r"\D", "", str(s))
    for line in jsonl.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        cid = rec["provenance"]["axis_card_id"]
        pack = packs.get(cid)
        if not pack or rec.get("persona_id") is None:
            continue
        others = pack.get("OTHER_PEOPLE", [])
        dobs = {str(pack["DATE_OF_BIRTH"])} if "DATE_OF_BIRTH" in pack else set()
        dobs |= {str(o["DATE_OF_BIRTH"]) for o in others if o.get("DATE_OF_BIRTH")}
        other_ids = set()
        if "OTHER_ID" in pack:
            other_ids.add(alnum(pack["OTHER_ID"]["value"] if isinstance(pack["OTHER_ID"], dict) else pack["OTHER_ID"]))
        for o in others:
            if "OTHER_ID" in o:
                other_ids.add(alnum(o["OTHER_ID"]["value"] if isinstance(o["OTHER_ID"], dict) else o["OTHER_ID"]))
        dev_ids = {alnum(pack["DEVICE_ID"])} if "DEVICE_ID" in pack else set()
        dev_ids |= {alnum(o["DEVICE_ID"]) for o in others if o.get("DEVICE_ID")}
        ips = {str(pack["IP_ADDRESS"]).lower()} if "IP_ADDRESS" in pack else set()
        ips |= {str(o["IP_ADDRESS"]).lower() for o in others if o.get("IP_ADDRESS")}
        org = pack.get("ORG") or {}
        org_digits = {dig(v) for v in org.values() if len(dig(v)) >= 6}

        for s in rec["spans"]:
            if not s.get("disclosed", True):
                continue
            lbl, form = s["label"], s["form"]
            norm = str(s.get("normalized") or s["text"])
            if s.get("owner") == "org":
                if org and lbl in ("TAX_CODE", "PHONE", "BANK_ACCOUNT") and dig(norm) and dig(norm) not in org_digits:
                    out.append(f"W PACK {cid}: org {lbl} {norm} not in pack ORG")
                continue
            if lbl == "DATE_OF_BIRTH" and dobs and norm not in dobs and not any(d.startswith(norm) for d in dobs):
                out.append(f"W PACK {cid}: DATE_OF_BIRTH {norm} not in pack ({sorted(dobs)})")
            elif lbl == "OTHER_ID" and other_ids and form == "complete" and alnum(s["text"]) not in other_ids:
                out.append(f"W PACK {cid}: OTHER_ID {s['text']!r} not in pack")
            elif lbl == "DEVICE_ID" and dev_ids and form == "complete" and alnum(s["text"]) not in dev_ids:
                out.append(f"W PACK {cid}: DEVICE_ID {s['text']!r} not in pack")
            elif lbl == "IP_ADDRESS" and ips and form == "complete" and norm.lower() not in ips:
                out.append(f"W PACK {cid}: IP_ADDRESS {norm} not in pack ({sorted(ips)})")
    return out


def check_batch(folder: Path, batch: str, model: str, effort: str, plan: Path, persona_of: dict, planted: dict,
                packs: dict):
    res = {"batch": batch, "integrity": [], "fatal": {}, "warnings": [], "pass": 0, "collisions": {}, "notes": None}
    notes = [folder / f"{batch}.notes.md", *sorted((folder / "retries").glob(f"{batch}_r*.notes.md"))]
    if notes[0].exists():  # the retry rounds' notes follow the first run's
        res["notes"] = "\n".join(f"[{n.stem.split('.')[0]}] {n.read_text(encoding='utf-8', errors='replace').strip()}"
                                 if i else n.read_text(encoding="utf-8", errors="replace").strip()
                                 for i, n in enumerate(notes) if n.exists())
    order = batch_order(plan, batch)
    res["total"] = len(order)
    path = folder / f"{batch}.json"
    if not path.exists():
        res["integrity"].append("output file missing")
        return res
    try:
        gen = json.loads(path.read_bytes().decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        res["integrity"].append(f"malformed JSON: {e}")
        return res
    res["integrity"] += schema_errors(gen)
    if res["integrity"]:
        return res
    ids = [r["axis_card_id"] for r in gen["records"]]
    if ids != order:
        res["integrity"].append(f"axis_card_id set/order mismatch: got {ids}, want {order}")
    for r in gen["records"]:
        cid = r["axis_card_id"]
        if cid in persona_of and r["persona_id"] != persona_of[cid]:
            res["integrity"].append(f"{cid}: persona_id {r['persona_id']!r}, want {persona_of[cid]!r}")
        if r["persona"] is not None:
            res["integrity"].append(f"{cid}: persona must be null")

    jsonl = folder / f"{batch}.jsonl"
    code, out, err = run(["convert", path, plan / "cards.json", jsonl, "--stage=seed", f"--model={model}",
                          f"--effort={effort}", f"--packs={plan / 'packs.json'}",
                          f"--assignments={plan / 'assignments.json'}",
                          f"--prompt_versions={prompt_versions_of(plan)}"])
    if code not in (0, 1) or "converted" not in out:
        res["integrity"].append(f"convert crashed (exit {code}): {err.strip()[-300:]}")
        return res
    for line in out.splitlines():
        m = re.match(r"REJECT (\S+): ", line) or re.match(r"F C\d\d (\S+): ", line)
        if m:
            res["fatal"].setdefault(m.group(1), []).append(line)
        elif re.match(r"W C\d\d ", line):
            res["warnings"].append(line)

    code, out, err = run(["validate", jsonl, plan / "personas.json", f"--packs={plan / 'packs.json'}"])
    if code not in (0, 1) or "records pass" not in out:
        res["integrity"].append(f"validate crashed (exit {code}): {err.strip()[-300:]}")
        return res
    card_of = {}  # record id -> axis_card_id; ids are derived from the card, so read them from the converted file
    for line in jsonl.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            card_of[rec["id"]] = rec["provenance"]["axis_card_id"]
    cur = None
    for line in out.splitlines():
        m = re.match(r"(?:FAIL|ok  ) (\S+)\s", line)
        if m:
            cur = card_of.get(m.group(1), m.group(1))
            continue
        m = re.match(r"\s+([FW]) (V\d\d) (.*)", line)
        if m and cur:
            entry = f"{m.group(1)} {m.group(2)} {cur}: {m.group(3)}"
            if m.group(1) == "F":
                res["fatal"].setdefault(cur, []).append(entry)
            else:
                res["warnings"].append(entry)
    if not res["integrity"]:
        res["pass"] = sum(1 for c in order if c not in res["fatal"])
    res["warnings"].extend(pack_fidelity_warnings(jsonl, packs))
    res["collisions"] = collisions(jsonl, planted)
    return res


def cmd_check(folder, first, last, model=None, plan=None, batches=None):
    folder = Path(folder) if Path(folder).is_absolute() else WS / folder
    gen, default_model = half_of(folder)  # the folder names the model that wrote the outputs
    model = model or default_model
    if model not in EFFORT:
        sys.exit(f"--model={model}: no effort known for it; add it to EFFORT")
    prefix = batch_prefix(batches, gen)
    plan = plan_dir(plan, prefix)
    assign = json.loads((plan / "assignments.json").read_text(encoding="utf-8"))
    persona_of = {a["axis_card_id"]: a["persona_id"] for a in assign}
    packs = json.loads((plan / "packs.json").read_text(encoding="utf-8"))
    scenarios = scenario_index()
    planted = {a["axis_card_id"]: scenarios[a["scenario_id"]]["collision"] for a in assign
               if scenarios.get(a["scenario_id"], {}).get("collision")}
    names = [batch_name(plan, prefix, n) for n in range(int(first), int(last) + 1)]
    results = [check_batch(folder, b, model, EFFORT[model], plan, persona_of, planted, packs) for b in names]

    print(f"== {folder.name} {names[0]}-{names[-1]}, model {model}, plan {plan.relative_to(WS)}")
    for r in results:
        failing = len(r["fatal"]) if not r["integrity"] else r["total"]
        print(f"{r['batch']}: {r['pass']}/{r['total']} pass, {failing} failing, {len(r['warnings'])} warnings")
    print(f"TOTAL {sum(r['pass'] for r in results)}/{sum(r['total'] for r in results)}")

    if any(r["integrity"] or r["fatal"] for r in results):
        print("\n== Fatal (send these lines to the batch's own subagent; no hand-editing)")
        for r in results:
            for line in r["integrity"]:
                print(f"{r['batch']}  INTEGRITY {line}")
            for lines in r["fatal"].values():
                for line in lines:
                    print(f"{r['batch']}  {line}")

    def rank(line):
        return (0 if "the pack has another" in line else 1 if " C05 " in line else 2 if " V20 " in line else 3, line)

    if any(r["warnings"] for r in results):
        print("\n== Warnings (each distinct line once, with its count)")
        print("   C05 'the pack has another X': a second X beside the pack's. Expected for another person; a defect")
        print("       under prompt v2 when it is the persona's own. C05 'the pack has no X': an invented X. Expected")
        print("       for another person; under prompt v2 the persona gets none. A pack value written with changed")
        print("       characters is no longer a warning: convert rejects it, see Fatal.")
        for r in results:
            seen = {}
            for line in r["warnings"]:
                seen[line] = seen.get(line, 0) + 1
            for line in sorted(seen, key=rank):
                print(f"{r['batch']}  {line}" + (f"  (x{seen[line]})" if seen[line] > 1 else ""))

    cols = [(r["batch"], cid, state, pair) for r in results for cid, (state, pair) in r["collisions"].items()]
    if cols:
        lost = [c for c in cols if c[2] != "kept"]
        print(f"\n== Planted name collisions: {len(cols) - len(lost)} of {len(cols)} kept")
        for batch, cid, state, pair in lost:
            why = "the name is in the text, the ordinary word is not" if state == "no word" else \
                "the name is not in the text (the card may not require PERSON)"
            print(f"{batch}  {cid}: {pair}: {why}")

    if any(r["notes"] for r in results):
        print("\n== Subagent notes (model output, for the review section of wave_report.md)")
        for r in results:
            if r["notes"] and r["notes"].lower() != "none":
                print(f"-- {r['batch']}")
                print(r["notes"])
    missing = [r["batch"] for r in results if r["notes"] is None]
    if missing and len(missing) != len(results):
        print(f"\nNo notes file from: {', '.join(missing)}")
    return 1 if any(r["pass"] != r["total"] for r in results) else 0


def cmd_merge(folder, number, round_, plan=None, batches=None):
    folder = Path(folder) if Path(folder).is_absolute() else WS / folder
    prefix = batch_prefix(batches, half_of(folder)[0])
    plan = plan_dir(plan, prefix)
    batch = batch_name(plan, prefix, number)
    main_path = folder / f"{batch}.json"
    retry_path = folder / "retries" / f"{batch}_r{int(round_)}.json"
    main = json.loads(main_path.read_text(encoding="utf-8"))
    retry = json.loads(retry_path.read_text(encoding="utf-8"))
    errs = schema_errors(retry)
    if errs:
        sys.exit(f"{retry_path.name}: " + "; ".join(errs))
    order = batch_order(plan, batch)
    new = {r["axis_card_id"]: r for r in retry["records"]}
    if len(new) != len(retry["records"]) or not set(new) <= set(order):
        sys.exit(f"{retry_path.name}: duplicate ids or ids outside {batch}: {sorted(new)}")
    old = {r["axis_card_id"]: r for r in main["records"]}
    merged = [new.get(c) or old.get(c) for c in order]
    missing = [c for c, r in zip(order, merged) if r is None]
    if missing:
        sys.exit(f"{batch}: still no record for {missing}")
    main_path.write_text(json.dumps({"records": merged}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{batch}: replaced {sorted(new)} from {retry_path.name}; {len(merged)} records in item order")
    return 0


def cmd_preflight(first=None, last=None, folder=None, plan=None, batches=None):
    bad = 0
    rendered = (DS / "prompts" / "rendered" / "seed_system_prompt.txt").read_text(encoding="utf-8")
    if not AGENT.exists():
        print(f"MISSING {AGENT.relative_to(WS)}: build it with the WAVE_PLAN.md §6.3 command, then start a NEW session")
        bad = 1
    else:
        body = AGENT.read_text(encoding="utf-8")
        head = body.split("---", 2)[1] if body.startswith("---") else ""
        for want in ("name: fable-seed-generator", "model: claude-fable-5-2", "effort: high", "tools: Read, Write"):
            if want not in head:
                print(f"AGENT FILE frontmatter lacks {want!r}")
                bad = 1
        if rendered not in body:
            print("STALE agent file: it does not contain the current rendered seed system prompt. Rebuild it "
                  "(WAVE_PLAN.md §6.3), then start a NEW session.")
            bad = 1
        elif not bad:
            print(f"ok   {AGENT.relative_to(WS)} carries the current rendered seed system prompt")
    if first is not None:
        from datetime import date
        folder = folder or f"Fable{date.today():%Y%m%d}"
        prefix = batch_prefix(batches, "fable")
        plan = plan_dir(plan, prefix)
        print(f"\nLaunch prompts ({folder}/ and {folder}/retries/ must exist):")
        for n in range(int(first), int(last) + 1):
            batch = batch_name(plan, prefix, n)
            if not (plan / "batches" / f"{batch}.txt").exists():
                print(f"MISSING batch file {batch}.txt")
                bad = 1
                continue
            print(f"\nBatch file: {plan / 'batches' / (batch + '.txt')}\nOutput file: {WS / folder / (batch + '.json')}")
    return bad


def main(argv):
    opts = dict(a[2:].split("=", 1) for a in argv[2:] if a.startswith("--") and "=" in a)
    args = [a for a in argv[2:] if not a.startswith("--")]
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "check" and len(args) == 3:
        sys.exit(cmd_check(*args, model=opts.get("model"), plan=opts.get("plan"), batches=opts.get("batches")))
    if cmd == "merge" and len(args) == 3:
        sys.exit(cmd_merge(*args, plan=opts.get("plan"), batches=opts.get("batches")))
    if cmd == "preflight" and len(args) in (0, 2, 3):
        sys.exit(cmd_preflight(*args, plan=opts.get("plan"), batches=opts.get("batches")))
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
