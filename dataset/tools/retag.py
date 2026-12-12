#!/usr/bin/env python3
"""Blind re-tag of test and test_ood records by a model family that did not write them
(GENERATION_GUIDELINE.md §11, research/human-review-bare-minimum.md). The tagger lists the Layer 1 values
and secrets of each record from its text alone; the differences from the stored labels go to a person.

Taggers: `astra` (GPT-6.3 Astra at high, in `codex exec` sessions) re-tags the records Fable and Neon
wrote; `fable` (Claude Fable 5.2 at high, in Claude Code subagents of type fable-retagger) re-tags the
records Astra wrote. A run is named <tagger>/<name> and lives in dataset/review/retag_<tagger>/<name>/.

    python3 dataset/tools/retag.py plan <tagger>/<run> [--n=50|all] [--seed=1] [--skip=<tagger>/<run>,...]
    python3 dataset/tools/retag.py run astra/<run> [--wait]
    python3 dataset/tools/retag.py agent
    python3 dataset/tools/retag.py launch fable/<run>
    python3 dataset/tools/retag.py collect fable/<run>
    python3 dataset/tools/retag.py diff <tagger>/<run>
    python3 dataset/tools/retag.py verdict <tagger>/<run> <flag>=<verdict> [<flag>=<verdict> ...]
    python3 dataset/tools/retag.py report <tagger>/<run>
    python3 dataset/tools/retag.py fixes <tagger>/<run>

plan     Draws from the test and test_ood records the tagger's family did not write: n records, spread
         over writer and split in proportion, or all of them. Writes plan.json, and the batch messages and
         the output schema to the run's working folder. A batch holds at most BATCH_WORDS words of record
         text under neutral keys: no record id, tags, card, value pack or writer. --skip leaves out the
         records that the named runs planned, so a later run covers only records added since.
run      Astra only. For each batch without a response: the five-hour quota gate of astra_wave.py, then
         a fresh `codex exec` session on gpt-6.3-astra at high, with prompts/retag_prompt.md as its
         instructions and the output schema; read-only sandbox, web search, apps, sub-agents and shell
         off. Checks the response and the session log, and records the balance before and after.
         Refuses to start while astra_wave.py runs or retries, since both draw on the same balance.
         Exit 3 at a quota hold; run it again after the reset to resume. With --wait it sleeps until
         the reset instead and carries on.
agent    Fable only. Renders .claude/agents/fable-retagger.md: claude-fable-5-2 at high, the Read and
         Write tools only, no CLAUDE.md, and as its body the re-tag prompt plus a File I/O block.
launch   Fable only. Prints the two-line launch prompt (`Batch file:` / `Output file:`) of every batch
         without a response, for subagents of type fable-retagger. Refuses when the agent file is not
         the current rendering of the prompt the run was planned with.
collect  Fable only. For every batch whose subagent has written its answer (raw/bNNN.json in the
         working folder): checks the answer against
         the batch and the output schema, and audits the subagent's transcript (model claude-fable-5-2,
         its only reads the batch file and its only write the output file; a general-purpose
         subagent, used when the session predates the agent file, must also carry the agent's whole
         body in its prompt). A good answer becomes
         responses/bNNN.json and the raw copy is deleted; a bad one is set aside as raw/bNNN.rejected.json
         for a relaunch.
diff     Finds every listed value in its record's text and compares the list with the stored spans
         (14 Layer 1 labels) and secrets (6 kinds). Writes flags.jsonl, every disagreement, and
         flags.md, the open ones with their context, for a person. Fixed rules close a flag, and the
         reason is logged. Dismissed: a stored value from the card's value pack that the tagger did not
         list (planted on purpose and checked by the validators); a value-pack value that the tagger
         calls undisclosed (the writers mark pack values disclosed even in a test fixture or seed
         file); a boundary that differs from the stored one only by a keyword or punctuation set apart
         from the value; and a two-label value that the tagger gives its first label only (the second
         label is the role the card gave the value, which the text need not show). Ambiguous: a partial
         value with no keyword that the two sides label differently, which the text cannot settle. A
         person sees the flags with a factual answer: a value only one side has, PII against a
         look-alike or a secret, other label, boundary and attribute differences.
verdict  Records a person's verdict on flags: label_error, <tagger>_error or unclear (verdicts.json).
report   Cost, values not located, agreement with the stored labels per label and writer, flags per
         type and per record, the verdicts so far and the go/no-go figures. Writes report.md.
fixes    Writes each flag judged label_error into dataset/review/label_fixes.jsonl as the tagger's side
         of the flag (record id, old and new item, change, reason, source), with the reviewer's reason
         from <run>/notes.json when there is one. A flag with more than one difference, a new first
         label or moved positions is listed for a fix written by hand. A record the fixes leave with no
         disclosed value gets a record-level fix (has_pii false, density zero). Then checks the whole
         file: every old item is in the current record, and no fixed record fails a validator check
         that it passed before.

Nothing here changes a record. The release assembly applies label_fixes.jsonl after reconversion
(guideline §11, step 4). A run's working files stay out of git, in .astra_runs/retag/<tagger>/<run>/: the
batch messages and the output schema (rebuilt from the plan and the records when missing), the subagents'
raw answers, Astra's session events and stderr, and diff.json (rebuilt by diff).
"""
import collections
import copy
import hashlib
import json
import random
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import astra_wave as W  # noqa: E402
from fill_plan import REGEX, release_units  # noqa: E402
import vipii as V  # noqa: E402
from vipii import digits, fold, nfc, norm_dob, norm_phone  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DS = ROOT / "dataset"
PROMPT = DS / "prompts" / "retag_prompt.md"
LOGS = ROOT / ".astra_runs" / "retag"
SESSIONS = Path.home() / ".codex" / "sessions"
TAGGERS = {
    "astra": {"name": "Astra", "model": "gpt-6.3-astra", "effort": "high", "via": "codex",
              "writers": ("claude-fable-5-2", "gemini-4-neon")},
    "fable": {"name": "Fable", "model": "claude-fable-5-2", "effort": "high", "via": "subagent",
              "writers": ("gpt-6.2-astra", "gpt-6.3-astra")},
}
TAG, T = "astra", TAGGERS["astra"]  # the tagger of the run being handled, set by run_dir()
AGENT = ROOT / ".claude" / "agents" / "fable-retagger.md"
TRANSCRIPTS = Path.home() / ".claude" / "projects" / re.sub(r"[/_]", "-", str(ROOT))
SPLITS = ("test", "test_ood")
LAYER1 = list(REGEX)
SECRET_KINDS = ["otp", "pin", "cvv", "card_expiry", "password", "api_key"]
FORMS = ["complete", "partial", "masked", "obfuscated", "split"]
BATCH_WORDS = 1500
ALLOWANCE = 8  # points a batch may use, raised to the largest drop of this run's batches so far
FLAGGED_SHARE = 0.2  # more records with an open flag than this: tighten the comparison before review
UNLOCATED_SHARE = 0.02
FIXES = DS / "review" / "label_fixes.jsonl"
LAYERS = {"pii": "spans", "secret": "secrets", "neg": "negatives"}
PLAN_OF = {"ac-seed-": DS / "seed", "ac-fill-": DS / "fill", "ac-topup-": DS / "topup", "ac-topup2-": DS / "topup2"}
SECOND_LABEL = "same first label; the stored second label is the role the card gave the value"
BARE_PARTIAL = "a partial value with no keyword; the text does not settle its label"
PACK_DISCLOSED = ("a value-pack value, which the writers mark disclosed even in a test fixture or seed file "
                  "(seed prompt, rule 5)")
NOT_PLANTED = {"notes", "value_pack_id", "LOOKALIKES", "CONFUSABLES", "SECRETS", "otp", "amount", "hotline",
               "non_dob_date", "product_code", "ref_id"}


# ---------------------------------------------------------------- files

def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def work_dir(out: Path) -> Path:
    """The run's working folder, which git ignores: .astra_runs/retag/<tagger>/<run>/."""
    return LOGS / TAG / out.name


def batch_message(texts) -> str:
    """A batch's user message: the text of each record under its neutral key."""
    return (f"Records: {len(texts)}.\n\n" + "\n\n".join(f"=== BEGIN {k} ===\n{t}\n=== END {k} ===" for k, t in texts)
            + "\n")


def work(out: Path, plan: dict, texts=None) -> Path:
    """The working folder with the output schema and every batch message, written from texts (key: text) or,
    for a batch whose message is missing, rebuilt from the plan and the records."""
    w = work_dir(out)
    if not (w / "schema.json").exists():
        write(w / "schema.json", schema())
    missing = [b for b in plan["batches"] if texts or not (w / "batches" / f"{b['name']}.txt").exists()]
    if missing and texts is None:
        ids, recs = {r["key"]: r["id"] for r in plan["records"]}, records_by_id()
        texts = {k: recs[ids[k]]["record"]["text"] for b in missing for k in b["keys"]}
    for b in missing:
        (w / "batches").mkdir(parents=True, exist_ok=True)
        (w / "batches" / f"{b['name']}.txt").write_text(batch_message([(k, texts[k]) for k in b["keys"]]), encoding="utf-8")
    return w


def run_dir(spec: str) -> Path:
    """dataset/review/retag_<tagger>/<run> for a spec <tagger>/<run>; sets the tagger being handled."""
    global TAG, T
    tagger, _, run = spec.rpartition("/")
    if tagger not in TAGGERS or not re.fullmatch(r"[a-z0-9_-]+", run):
        sys.exit(f"run {spec!r}: name it <tagger>/<run>, with tagger one of {', '.join(TAGGERS)} and run in "
                 "lowercase letters, digits, - and _")
    TAG, T = tagger, TAGGERS[tagger]
    return DS / "review" / f"retag_{tagger}" / run


def load_plan(spec: str) -> dict:
    p = run_dir(spec) / "plan.json"
    if not p.exists():
        sys.exit(f"no plan for {spec}: python3 dataset/tools/retag.py plan {spec}")
    return read(p)


def verdicts_allowed() -> tuple:
    return ("label_error", f"{TAG}_error", "unclear")


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def schema() -> dict:
    """Strict structured output: every object closed, every key required, optional values nullable."""
    obj = lambda props: {"type": "object", "additionalProperties": False, "required": list(props), "properties": props}
    pii = obj({"labels": {"type": "array", "items": {"type": "string", "enum": LAYER1}},
               "surface": {"type": "string"},
               "occurrence": {"type": ["integer", "null"]},
               "form": {"type": "string", "enum": FORMS},
               "owner": {"type": "string", "enum": ["person", "org"]},
               "disclosed": {"type": "boolean"}})
    secret = obj({"kind": {"type": "string", "enum": SECRET_KINDS},
                  "surface": {"type": "string"},
                  "occurrence": {"type": ["integer", "null"]}})
    rec = obj({"key": {"type": "string"},
               "pii": {"type": "array", "items": pii},
               "secrets": {"type": "array", "items": secret}})
    return obj({"records": {"type": "array", "items": rec}})


def release_records(writers=None, splits=SPLITS, pending_ok=False) -> list:
    """Release records of the given writers and splits (None: all), in release order. A card with no record
    on disk stops the tool, unless pending_ok (a plan still being generated, such as the second top-up)."""
    out = []
    for u in release_units():
        rec = u["record"]
        if (splits and u["split"] not in splits) or (writers and u["model"] not in writers):
            continue
        if rec is None:
            if pending_ok:
                continue
            sys.exit(f"{u['card']['axis_card_id']}: no record on disk")
        if rec["provenance"]["model"] != u["model"]:
            sys.exit(f"{rec['id']}: written by {rec['provenance']['model']}, planned for {u['model']}")
        out.append({"record": rec, "split": u["split"], "writer": u["model"]})
    return out


def candidates(pending_ok=False) -> list:
    """The test and test_ood records that the tagger's family did not write."""
    return release_records(T["writers"], pending_ok=pending_ok)


def records_by_id() -> dict:
    """Every release record, by id."""
    return {c["record"]["id"]: c for c in release_records(None, None, pending_ok=True)}


# ---------------------------------------------------------------- plan

def cmd_plan(spec: str, n: str = "50", seed: int = 1, skip: str = ""):
    skipped, skip_runs = set(), [x for x in skip.split(",") if x]
    for other in skip_runs:
        skipped |= {r["id"] for r in load_plan(other)["records"]}
    out = run_dir(spec)
    run = spec.rpartition("/")[2]
    if out.exists() or work_dir(out).exists():
        sys.exit(f"{rel(out)} or {rel(work_dir(out))} exists; a run is planned once")
    pool = [c for c in candidates() if c["record"]["id"] not in skipped]
    if not pool:
        sys.exit("no record left to plan")
    rng = random.Random(seed)
    if n == "all":
        chosen = list(pool)
    else:
        n = int(n)
        strata = collections.defaultdict(list)
        for c in pool:
            strata[(c["writer"], c["split"])].append(c)
        quota = {k: n * len(v) / len(pool) for k, v in strata.items()}
        take = {k: int(q) for k, q in quota.items()}
        for k in sorted(quota, key=lambda k: (quota[k] - take[k], k), reverse=True)[:n - sum(take.values())]:
            take[k] += 1
        chosen = [c for k in sorted(strata) for c in rng.sample(strata[k], take[k])]
    rng.shuffle(chosen)
    records, batches, batch, words, texts = [], [], [], 0, {}
    for i, c in enumerate(chosen, 1):
        rec = c["record"]
        w = len(rec["text"].split())
        key = f"r{i:04d}" if len(chosen) > 999 else f"r{i:03d}"
        records.append({"key": key, "id": rec["id"], "axis_card_id": rec["provenance"]["axis_card_id"],
                        "writer": c["writer"], "split": c["split"], "length": rec["axes"]["length"], "words": w})
        if batch and words + w > BATCH_WORDS:
            batches.append(batch)
            batch, words = [], 0
        batch.append((key, w))
        texts[key] = rec["text"]
        words += w
    if batch:
        batches.append(batch)
    plan = {"run": run, "tagger": TAG, "created": W.now().isoformat(), "seed": seed, "n": len(records),
            "model": T["model"], "effort": T["effort"], "writers": list(T["writers"]), "prompt": str(PROMPT.relative_to(ROOT)), "prompt_sha256": sha(PROMPT),
            "batch_words": BATCH_WORDS, "skipped_runs": skip_runs, "records": records, "batches": []}
    for i, b in enumerate(batches, 1):
        plan["batches"].append({"name": f"b{i:03d}", "keys": [k for k, _ in b], "words": sum(w for _, w in b)})
    write(out / "plan.json", plan)
    work(out, plan, texts)
    mix = collections.Counter((r["writer"], r["split"]) for r in records)
    print(f"wrote {rel(out)}: {len(records)} records, {sum(r['words'] for r in records)} words, "
          f"{len(batches)} batches; " + ", ".join(f"{w} {s} {k}" for (w, s), k in sorted(mix.items())))
    print(f"lengths {dict(collections.Counter(r['length'] for r in records))}; records with no stored Layer 1 "
          f"span: {sum(not in_scope(c['record']['spans']) for c in chosen)}")


# ---------------------------------------------------------------- run

def wave_running() -> bool:
    return subprocess.run(["pgrep", "-f", r"astra_wave\.py (run|retry)"], capture_output=True).returncode == 0


def verify_session(session: str, message: str) -> list:
    """The session log carries the re-tag prompt as its instructions, the batch as the user message, and
    gpt-6.3-astra at high."""
    files = list(SESSIONS.glob(f"*/*/*/*{session}*.jsonl"))
    if len(files) != 1:
        return [f"session log for {session}: {len(files)} files found"]
    events = [json.loads(line) for line in files[0].read_text(encoding="utf-8").splitlines()]
    prompt, problems = PROMPT.read_text(encoding="utf-8").strip(), []
    if not any(prompt in ((e["payload"].get("base_instructions") or {}).get("text") or "")
               for e in events if e["type"] == "session_meta"):
        problems.append("session log: base instructions are not the re-tag prompt")
    if not any(e["payload"].get("role") == "user" and any(message.strip() in (c.get("text") or "")
                                                          for c in e["payload"].get("content") or [])
               for e in events if e["type"] == "response_item"):
        problems.append("session log: the batch is not the user message")
    ctx = [e["payload"] for e in events if e["type"] == "turn_context"]
    if not ctx or not all((c.get("model"), c.get("effort")) == (T["model"], T["effort"]) for c in ctx):
        problems.append(f"session log: model/effort {[(c.get('model'), c.get('effort')) for c in ctx]}")
    return problems


def check_response(obj, keys: list) -> str:
    """'' when the response has one well-formed entry per key of the batch, else what is wrong."""
    if not isinstance(obj, dict) or set(obj) != {"records"} or not isinstance(obj["records"], list):
        return "not {records: [...]}"
    got = [r.get("key") for r in obj["records"]]
    if sorted(got) != sorted(keys):
        return f"keys {got}, expected {keys}"
    for r in obj["records"]:
        if set(r) != {"key", "pii", "secrets"}:
            return f"{r.get('key')}: keys {sorted(r)}"
        for it in r["pii"]:
            if not 1 <= len(it["labels"]) <= 2 or not set(it["labels"]) <= set(LAYER1) or not it["surface"].strip():
                return f"{r['key']}: bad entry {it}"
        for it in r["secrets"]:
            if it["kind"] not in SECRET_KINDS or not it["surface"].strip():
                return f"{r['key']}: bad secret {it}"
    return ""


def cmd_run(spec: str, wait: bool = False):
    out, plan = run_dir(spec), load_plan(spec)
    if T["via"] != "codex":
        sys.exit(f"{spec}: {T['name']} batches run in subagents: retag.py launch {spec}, then collect {spec}")
    logs = work(out, plan)
    if sha(PROMPT) != plan["prompt_sha256"]:
        sys.exit(f"{PROMPT.relative_to(ROOT)} changed since this run was planned; plan a new run")
    if wave_running():
        sys.exit("an Astra wave is running (astra_wave.py run or retry); start the re-tag after it")
    drops = []
    for b in plan["batches"]:
        name, resp = b["name"], out / "responses" / f"{b['name']}.json"
        meta_file = out / "meta" / f"{name}.json"
        if resp.exists():
            m = read(meta_file) if meta_file.exists() else {}
            if "after" in m:
                drops.append(m["before"] - m["after"])
            continue
        allowance = max([ALLOWANCE] + drops)
        opening, reset = W.read_balance()
        while opening - allowance < W.RESERVE:
            print(f"QUOTA HOLD before {name}: {opening}% available, allowance {allowance}, reserve {W.RESERVE}%; "
                  f"resets {reset:%Y-%m-%d %H:%M:%S} ICT. "
                  + ("Waiting for the reset." if wait else "Run it again after the reset to resume."), flush=True)
            if not wait:
                sys.exit(3)
            time.sleep(max(60, (reset - W.now()).total_seconds() + 90))
            opening, reset = W.read_balance()
        meta = {"before": opening, "reset_before": reset.isoformat(), "started": W.now().isoformat(),
                "model": T["model"], "effort": T["effort"], "words": b["words"], "records": len(b["keys"])}
        message = (logs / "batches" / f"{name}.txt").read_text(encoding="utf-8")
        last, events, stderr = (logs / f"{name}.{s}" for s in ("response.json", "events.jsonl", "stderr"))
        cmd = [W.codex(), "-a", "never", "exec", "--ignore-user-config", "-m", T["model"],
               "-c", f'model_reasoning_effort="{T["effort"]}"', "-c", "model_instructions_file=" + json.dumps(str(PROMPT)),
               "-c", "features.apps=false", "-c", 'web_search="disabled"', "-c", "features.multi_agent=false",
               "-c", "features.shell_tool=false", "--sandbox", "read-only",
               "--output-schema", str(logs / "schema.json"), "--json", "-o", str(last), "-"]
        with events.open("w") as ev, stderr.open("w") as err:
            proc = subprocess.run(cmd, cwd=ROOT, input=message, text=True, stdout=ev, stderr=err)
        for line in events.read_text().splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event.get("type") == "thread.started":
                meta["session"] = event["thread_id"]
            if event.get("type") == "error":
                print("codex error:", str(event.get("message", ""))[:300], flush=True)
        write(meta_file, meta)
        if proc.returncode:
            sys.exit(f"{name}: codex exited {proc.returncode}; see {rel(stderr)}")
        try:
            obj = json.loads(last.read_text(encoding="utf-8"))
        except ValueError as e:
            sys.exit(f"{name}: response is not JSON ({e}); see {rel(last)}")
        problem = check_response(obj, b["keys"])
        if problem or not meta.get("session"):
            sys.exit(f"{name}: {problem or 'no session id'}; see {rel(last)}")
        write(resp, obj)
        meta["problems"] = verify_session(meta["session"], message)
        after, reset_after = W.read_balance()
        meta.update(after=after, reset_after=reset_after.isoformat())
        write(meta_file, meta)
        drops.append(opening - after)
        listed = sum(len(r["pii"]) + len(r["secrets"]) for r in obj["records"])
        print(f"{name}: {len(b['keys'])} records, {b['words']} words, {listed} values listed; balance {opening}% -> "
              f"{after}%; session {meta['session']}", flush=True)
        for p in meta["problems"]:
            print("PROBLEM", p, flush=True)
    print(f"DONE {spec}: {len(plan['batches'])} batches; next: python3 dataset/tools/retag.py diff {spec}")


# ---------------------------------------------------------------- Fable subagents

def render_agent() -> str:
    """The fable-retagger agent file: model and effort pinned, Read and Write only, no CLAUDE.md, and as its
    body the re-tag prompt plus how to read the batch and write the answer."""
    f = TAGGERS["fable"]
    body = PROMPT.read_text(encoding="utf-8").strip()
    return f"""---
name: fable-retagger
description: Blind re-tag of one batch of dataset records for dataset/tools/retag.py. Launched only by `retag.py launch fable/<run>`.
model: {f["model"]}
effort: {f["effort"]}
tools: Read, Write
omitClaudeMd: true
---

{body}

## File I/O

Here the records are not in the user message. The request gives two absolute paths:

    Batch file: <path of a .txt file>
    Output file: <path of a .json file>

1. Read the batch file with the Read tool. It holds the records, framed as described above. Read no
   other file: the text of the records is all you work from.
2. Write your answer to the output file with the Write tool, once: one JSON object with one entry per
   record, in the order given, and nothing else in the file (no code fence, no comment). Its shape:

       {{"records": [{{"key": "r001",
                       "pii": [{{"labels": ["PHONE"], "surface": "0912 345 678", "occurrence": null,
                                 "form": "complete", "owner": "person", "disclosed": true}}],
                       "secrets": [{{"kind": "otp", "surface": "582906", "occurrence": null}}]}}]}}

   `labels` holds one or two of the 14 label names above, `kind` one of the 6 secret kinds, `form` one
   of complete, partial, masked, obfuscated, split, and `owner` person or org. `occurrence` is null or
   a number, as described above.
3. Finish with one line: `done <number of records> records`.
"""


def cmd_agent():
    AGENT.parent.mkdir(parents=True, exist_ok=True)
    AGENT.write_text(render_agent(), encoding="utf-8")
    print(f"wrote {rel(AGENT)} from {rel(PROMPT)}. A Claude Code session loads agent files when it starts: "
          "start a new session if this one does not list fable-retagger.")


def need_subagent_run(spec: str):
    out, plan = run_dir(spec), load_plan(spec)
    if T["via"] != "subagent":
        sys.exit(f"{spec}: {T['name']} batches run in codex sessions: retag.py run {spec}")
    if sha(PROMPT) != plan["prompt_sha256"]:
        sys.exit(f"{rel(PROMPT)} changed since {spec} was planned; plan a new run")
    if not AGENT.exists() or AGENT.read_text(encoding="utf-8") != render_agent():
        sys.exit(f"{rel(AGENT)} is not the current rendering of the prompt: python3 dataset/tools/retag.py agent")
    return out, plan


def cmd_launch(spec: str):
    out, plan = need_subagent_run(spec)
    w = work(out, plan)
    (w / "raw").mkdir(parents=True, exist_ok=True)
    todo = [b for b in plan["batches"] if not (out / "responses" / f"{b['name']}.json").exists()]
    for b in todo:
        print(f"--- {b['name']} ({len(b['keys'])} records, {b['words']} words)")
        print(f"Batch file: {w / 'batches' / (b['name'] + '.txt')}")
        print(f"Output file: {w / 'raw' / (b['name'] + '.json')}")
    print(f"{len(todo)} of {len(plan['batches'])} batches to launch, each in a fresh subagent of type fable-retagger "
          f"with the two lines above as its prompt; then python3 dataset/tools/retag.py collect {spec}")


def audit_transcript(batch: Path, raw: Path):
    """The subagent that wrote raw: agent type fable-retagger, model and effort of the tagger, and no tool
    use but reading the batch file, writing the output file and handing back. (problems, agent id)."""
    needle = f"Output file: {raw}"
    found, first_lines = [], {}
    for f in TRANSCRIPTS.glob("*/subagents/agent-*.jsonl"):
        with f.open(encoding="utf-8") as fh:
            first = fh.readline()
        if needle in first:
            found.append(f)
            first_lines[f] = first
    if not found:
        return [f"no subagent transcript names {raw.name}"], None
    f = max(found, key=lambda x: x.stat().st_mtime)
    agent = f.stem.removeprefix("agent-")
    problems = []
    meta_file = f.with_name(f.stem + ".meta.json")
    meta = read(meta_file) if meta_file.exists() else {}
    kind = meta.get("agentType")
    if kind == "general-purpose":  # a session started before the agent file: the body comes as the prompt
        body = render_agent().split("---\n", 2)[2].strip()
        prompt = json.loads(first_lines[f])["message"]["content"]
        prompt = prompt if isinstance(prompt, str) else " ".join(c.get("text", "") for c in prompt)
        if " ".join(body.split()) not in " ".join(prompt.split()):
            problems.append("general-purpose subagent without the full fable-retagger body as its prompt")
    elif kind != "fable-retagger":
        problems.append(f"agent type {kind!r}")
    models, efforts = set(), set()
    for line in f.read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        if e.get("type") == "api-request":
            efforts |= set(re.findall(r'"effort": "(\w+)"', json.dumps(e.get("params", {}))))
        if e.get("type") != "assistant":
            continue
        models.add(e["message"].get("model"))
        for it in e["message"].get("content", []):
            if it.get("type") != "tool_use":
                continue
            name, inp = it["name"], it.get("input", {})
            if name == "Read" and inp.get("file_path") == str(batch):
                continue
            if name == "Write" and inp.get("file_path") == str(raw):
                continue
            if name == "SubagentHandback":
                continue
            problems.append(f"tool use {name} {inp.get('file_path', '')}".strip())
    if models != {T["model"]}:
        problems.append(f"models {sorted(m for m in models if m)}")
    if efforts != {T["effort"]}:
        problems.append(f"efforts {sorted(efforts)}")
    return problems, f"{agent} ({kind})"


def cmd_collect(spec: str):
    out, plan = need_subagent_run(spec)
    w = work_dir(out)
    validator = __import__("jsonschema").Draft202012Validator(schema())
    for b in plan["batches"]:
        name = b["name"]
        resp, raw = out / "responses" / f"{name}.json", w / "raw" / f"{name}.json"
        if resp.exists() or not raw.exists():
            continue
        problem = ""
        try:
            obj = json.loads(raw.read_text(encoding="utf-8"))
        except ValueError as e:
            problem = f"not JSON ({e})"
        if not problem:
            errors = [e.message for e in validator.iter_errors(obj)]
            problem = f"schema: {errors[0][:200]}" if errors else check_response(obj, b["keys"])
        problems, agent = audit_transcript(w / "batches" / f"{name}.txt", raw)
        if problem or problems:
            raw.replace(raw.with_name(f"{name}.rejected.json"))
            print(f"{name}: REJECTED ({'; '.join(filter(None, [problem] + problems))}); relaunch it")
            continue
        write(resp, obj)
        raw.unlink()
        write(out / "meta" / f"{name}.json", {"model": T["model"], "effort": T["effort"], "agent": agent,
                                               "words": b["words"], "records": len(b["keys"]),
                                               "collected": W.now().isoformat(), "problems": []})
        listed = sum(len(r["pii"]) + len(r["secrets"]) for r in obj["records"])
        print(f"{name}: {len(b['keys'])} records, {b['words']} words, {listed} values listed; agent {agent}")
    done = [b["name"] for b in plan["batches"] if (out / "responses" / f"{b['name']}.json").exists()]
    left = [b["name"] for b in plan["batches"] if b["name"] not in done]
    print(f"{len(done)} of {len(plan['batches'])} batches answered" + (f"; left: {', '.join(left)}" if left else
          f"; next: python3 dataset/tools/retag.py diff {spec}"))


# ---------------------------------------------------------------- diff

def in_scope(spans) -> list:
    return [s for s in spans if {s["label"], *s.get("alt_labels", [])} & set(LAYER1)]


def labels_of(s) -> list:
    return [s["label"], *s.get("alt_labels", [])]


def find(text: str, surface: str, occurrence):
    """Spans of the surface in the text, and how they were found. With no occurrence: every standalone
    copy (word boundaries on both sides), else every copy, else every copy with any run of whitespace.
    With an occurrence: that copy, counting every appearance of the string, a copy inside a longer value
    included, as the prompt asks (a partial `7214` after its full number `B4177214` is occurrence 2).
    Empty when not found, or when the occurrence does not exist."""
    surface = nfc(surface).strip()
    if not surface:
        return [], "empty"
    exact = re.escape(surface)
    loose = r"\s+".join(re.escape(p) for p in surface.split())
    modes = (("exact", exact), ("whitespace", loose)) if occurrence is not None else \
        (("exact", rf"(?<![^\W_]){exact}(?![^\W_])"), ("inside a word", exact), ("whitespace", loose))
    for how, pat in modes:
        hits = [m.span() for m in re.finditer(pat, text)]
        if hits:
            break
    else:
        return [], "not found"
    if occurrence is None:
        return hits, how
    if 1 <= occurrence <= len(hits):
        return [hits[occurrence - 1]], how
    return [], f"occurrence {occurrence} of {len(hits)}"


def overlaps(a, b) -> bool:
    return a["start"] < b["end"] and b["start"] < a["end"]


def core(s: str) -> str:
    return re.sub(r"[^0-9a-z@]", "", fold(s))


def canon(label: str, s: str) -> str:
    s = nfc(s or "")
    if label == "PHONE":
        return norm_phone(s) or digits(s)
    if label == "DATE_OF_BIRTH":
        return norm_dob(s) or digits(s)
    if label == "EMAIL":
        return s.strip().lower()
    return core(s)


def pack_strings(obj, skip=NOT_PLANTED) -> list:
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, dict):
        return [v for k, x in obj.items() if k not in skip for v in pack_strings(x, skip)]
    if isinstance(obj, list):
        return [v for x in obj for v in pack_strings(x, skip)]
    return []


_packs = {}


def pack_of(axis_card_id: str) -> dict:
    for prefix, plan in PLAN_OF.items():
        if axis_card_id.startswith(prefix):
            if plan not in _packs:
                _packs[plan] = read(plan / "packs.json")
            return _packs[plan].get(axis_card_id, {})
    return {}


def planted_span(s, pack) -> bool:
    values = [v for v in pack_strings(pack) if v]
    for label in labels_of(s):
        mine = {canon(label, x) for x in (s.get("normalized"), s["text"]) if x} - {""}
        if mine & {canon(label, v) for v in values}:
            return True
    return False


def planted_secret(x, pack) -> bool:
    values = list((pack.get("SECRETS") or {}).values()) + ([pack["otp"]] if isinstance(pack.get("otp"), str) else [])
    return core(x["text"]) in {core(v) for v in values} - {""}


def keyword_only(text, a, g) -> bool:
    """The tagger's span holds the stored one plus words without digits, set apart from the value by a space
    or punctuation: a keyword or title that the tagging rules keep outside the tag."""
    if not (a["start"] <= g["start"] and a["end"] >= g["end"]):
        return False
    pre, post = text[a["start"]:g["start"]], text[g["end"]:a["end"]]
    if re.search(r"\d", pre + post):
        return False
    apart_pre = not pre or not text[g["start"] - 1].isalnum()
    apart_post = not post or not text[g["end"]].isalnum()
    return apart_pre and apart_post


def item_view(x) -> dict:
    """What a flag shows of one side: its layer (pii, secret or neg), labels or kind, text and attributes."""
    v = {"layer": x["layer"], "text": x["text"], "start": x["start"], "end": x["end"]}
    if x["layer"] == "pii":
        v.update(labels=x["labels"] if "labels" in x else labels_of(x), form=x["form"],
                 owner=x.get("owner", "person"), disclosed=x["disclosed"])
    else:
        v["kind"] = x["kind"]
    if "found" in x:
        v["found"] = x["found"]
    return v


def show(v) -> str:
    if not v:
        return "nothing"
    if v["layer"] == "pii":
        return (f"{'+'.join(v['labels'])} `{v['text']}` ({v['form']}, {v['owner']}, "
                f"{'disclosed' if v['disclosed'] else 'not disclosed'})")
    return f"{'SECRET' if v['layer'] == 'secret' else 'NEG'}:{v['kind']} `{v['text']}`"


def context(text: str, astra=None, stored=None) -> str:
    """80 characters either side, the tagger's span in «…» and the stored one in ⟪…⟫, line breaks as ⏎."""
    items = [x for x in (astra, stored) if x]
    lo = max(0, min(i["start"] for i in items) - 80)
    hi = min(len(text), max(i["end"] for i in items) + 80)
    # closings before openings at one position; the span that opened last closes first
    marks = [(x["start"], 1, -x["end"], i, o) for i, (x, o) in enumerate(((stored, "⟪"), (astra, "«"))) if x] + \
            [(x["end"], 0, -x["start"], i, c) for i, (x, c) in enumerate(((astra, "»"), (stored, "⟫"))) if x]
    out, pos = [], lo
    for at, _, _, _, m in sorted(marks):
        out += [text[pos:at], m]
        pos = at
    out.append(text[pos:hi])
    return ("…" if lo else "") + "".join(out).replace("\n", " ⏎ ") + ("…" if hi < len(text) else "")


def compare(rec: dict, entry: dict, pack: dict):
    """Flags for one record, the tagger's located items, and its values that could not be located."""
    text = rec["text"]
    stored = [{**x, "layer": "pii"} for x in rec["spans"]]
    stored_secrets = [{**x, "layer": "secret"} for x in rec["secrets"]]
    negatives = [{**x, "layer": "neg"} for x in rec["negatives"]]
    scope = in_scope(stored)
    astra, secrets, unlocated = [], [], []
    for it in entry["pii"]:
        hits, how = find(text, it["surface"], it["occurrence"])
        if not hits:
            unlocated.append({**it, "why": how})
        for s, e in hits:
            astra.append({"layer": "pii", "start": s, "end": e, "text": text[s:e], "labels": it["labels"], "form": it["form"],
                          "owner": it["owner"], "disclosed": it["disclosed"], "found": how})
    for it in entry["secrets"]:
        hits, how = find(text, it["surface"], it["occurrence"])
        if not hits:
            unlocated.append({**it, "why": how})
        for s, e in hits:
            secrets.append({"layer": "secret", "start": s, "end": e, "text": text[s:e], "kind": it["kind"], "found": how})
    dedupe = lambda xs, key: list({key(x): x for x in xs}.values())
    astra = dedupe(astra, lambda x: (x["start"], x["end"], tuple(x["labels"])))
    secrets = dedupe(secrets, lambda x: (x["start"], x["end"], x["kind"]))
    flags = []

    def flag(kind, a=None, g=None, dismissed=None, note="", ambiguous=None):
        flags.append({"type": kind, "status": "dismissed" if dismissed else "ambiguous" if ambiguous else "open",
                      "reason": dismissed or ambiguous, "note": note,
                      "tagger": item_view(a) if a else None, "stored": item_view(g) if g else None,
                      "context": context(text, a, g)})

    def pair(a, g, same_kind, attrs_differ=False):
        """One flag for a pair of overlapping items of the same layer, naming every difference."""
        diffs = [d for d, differs in (("label", not same_kind), ("boundary", core(a["text"]) != core(g["text"])),
                                      ("attribute", attrs_differ)) if differs]
        if diffs == ["boundary"] and keyword_only(text, a, g):
            flag("boundary", a, g, "keyword or punctuation outside the value")
        elif diffs == ["attribute"] and a["layer"] == "pii" and a["owner"] == g.get("owner", "person") \
                and g["disclosed"] and not a["disclosed"] and planted_span(g, pack):
            flag("attribute", a, g, PACK_DISCLOSED)
        elif diffs == ["label"] and a["layer"] == "pii" and a["labels"][0] == g["label"] \
                and set(a["labels"]) < set(labels_of(g)):
            flag("label", a, g, SECOND_LABEL)
        elif diffs == ["label"] and a["layer"] == "pii" and a["labels"][0] != g["label"] \
                and a["form"] == g["form"] == "partial" and g.get("ctx") == "none":
            flag("label", a, g, ambiguous=BARE_PARTIAL)
        elif diffs:
            flag(diffs[0], a, g, note="; ".join(f"{d} differs" for d in diffs) if len(diffs) > 1 else "")

    best = lambda x, items: max(items, key=lambda y: min(x["end"], y["end"]) - max(x["start"], y["start"]))
    for a in astra:
        hit = [g for g in stored if overlaps(a, g)]
        if hit:
            g = best(a, hit)
            if g not in scope:
                flag("label", a, g, note="stored as a label outside Layer 1")
            else:
                pair(a, g, set(a["labels"]) == set(labels_of(g)),
                     a["owner"] != g.get("owner", "person") or a["disclosed"] != g["disclosed"])
            continue
        other = [x for x in stored_secrets + negatives if overlaps(a, x)]
        if other:
            o = best(a, other)
            flag("kind", a, o, note=f"stored as {'a secret' if o['layer'] == 'secret' else 'a look-alike'}")
        else:
            flag("tagger_only", a)
    for x in secrets:
        same = [s for s in stored_secrets if overlaps(x, s)]
        if same:
            s = best(x, same)
            pair(x, s, s["kind"] == x["kind"])
            continue
        other = [y for y in stored + negatives if overlaps(x, y)]
        if other:
            o = best(x, other)
            flag("kind", x, o, note=f"stored as {'PII' if o['layer'] == 'pii' else 'a look-alike'}")
        else:
            flag("tagger_only", x)
    for g in scope:
        if not any(overlaps(g, x) for x in astra + secrets):
            flag("stored_only", None, g, "value from the card's value pack" if planted_span(g, pack) else None)
    for s in stored_secrets:
        if not any(overlaps(s, x) for x in astra + secrets):
            flag("stored_only", None, s, "secret from the card's value pack" if planted_secret(s, pack) else None)
    return flags, astra, secrets, unlocated


def cmd_diff(spec: str):
    out, plan = run_dir(spec), load_plan(spec)
    by_id = records_by_id()
    meta = {r["key"]: r for r in plan["records"]}
    all_flags, stats = [], {"answered": 0, "listed": 0, "located": 0, "unlocated": [], "spans": [], "secrets": [],
                            "flagged_records": 0, "words": 0}
    for b in plan["batches"]:
        resp = out / "responses" / f"{b['name']}.json"
        if not resp.exists():
            continue
        for entry in read(resp)["records"]:
            m = meta[entry["key"]]
            c = by_id[m["id"]]
            rec = c["record"]
            flags, astra, secrets, unlocated = compare(rec, entry, pack_of(m["axis_card_id"]))
            stats["answered"] += 1
            stats["words"] += m["words"]
            stats["listed"] += len(entry["pii"]) + len(entry["secrets"])
            stats["located"] += len(entry["pii"]) + len(entry["secrets"]) - len(unlocated)
            stats["unlocated"] += [{"key": m["key"], **u} for u in unlocated]
            for g in in_scope(rec["spans"]):
                found = [a for a in astra if overlaps(a, g)]
                stats["spans"].append({"writer": m["writer"], "labels": "+".join(labels_of(g)), "found": bool(found),
                                       "same_labels": any(set(a["labels"]) == set(labels_of(g)) for a in found),
                                       "same_primary": any(a["labels"][0] == g["label"] for a in found),
                                       "same_attrs": any(a["owner"] == g.get("owner", "person") and a["disclosed"] == g["disclosed"]
                                                         for a in found)})
            for s in rec["secrets"]:
                found = [x for x in secrets if overlaps(x, s)]
                stats["secrets"].append({"writer": m["writer"], "kind": s["kind"], "found": bool(found),
                                         "same_kind": any(x["kind"] == s["kind"] for x in found)})
            stats["flagged_records"] += any(f["status"] == "open" for f in flags)
            for i, f in enumerate(flags, 1):
                all_flags.append({"id": f"{m['key']}-{i:02d}", "key": m["key"], "record_id": m["id"],
                                  "axis_card_id": m["axis_card_id"], "writer": m["writer"], "split": m["split"], **f})
    with (out / "flags.jsonl").open("w", encoding="utf-8") as fh:
        for f in all_flags:
            fh.write(json.dumps(f, ensure_ascii=False) + "\n")
    write(work_dir(out) / "diff.json", stats)
    opened = [f for f in all_flags if f["status"] == "open"]
    lines = [f"# Open flags, re-tag run `{spec}`", "",
             f"{len(opened)} open flags on {stats['flagged_records']} of {stats['answered']} records; "
             f"{sum(f['status'] == 'dismissed' for f in all_flags)} dismissed and "
             f"{sum(f['status'] == 'ambiguous' for f in all_flags)} marked ambiguous by rule (in flags.jsonl). "
             "Writers are not shown here. "
             f"In each context, {T['name']}'s span is in «…» and the stored one in ⟪…⟫.", "",
             f"Record a verdict: `python3 dataset/tools/retag.py verdict {spec} <flag>={'|'.join(verdicts_allowed())}`. "
             "A label error is fixed in `dataset/review/label_fixes.jsonl` (guideline §11, step 4).", ""]
    for key, fs in collections.OrderedDict((f["key"], [x for x in opened if x["key"] == f["key"]]) for f in opened).items():
        lines += [f"## {key} · `{fs[0]['axis_card_id']}` · {fs[0]['split']}", ""]
        for f in fs:
            lines.append(f"- `{f['id']}` **{f['type']}**{' — ' + f['note'] if f['note'] else ''}: "
                         f"{T['name']} {show(f['tagger'])}; stored {show(f['stored'])}")
            lines.append(f"  > {f['context']}")
        lines.append("")
    (out / "flags.md").write_text("\n".join(lines), encoding="utf-8")
    types = collections.Counter((f["type"], f["status"]) for f in all_flags)
    print(f"{stats['answered']} records compared; {stats['listed']} values listed, {len(stats['unlocated'])} not located")
    print("flags (open/dismissed/ambiguous): " + ", ".join(
        f"{t} {types[(t, 'open')]}/{types[(t, 'dismissed')]}/{types[(t, 'ambiguous')]}"
        for t in ("tagger_only", "stored_only", "label", "boundary", "attribute", "kind")))
    print(f"records with an open flag: {stats['flagged_records']} of {stats['answered']}; wrote "
          f"{rel(out / 'flags.jsonl')} and {rel(out / 'flags.md')}")


# ---------------------------------------------------------------- verdicts and report

def cmd_verdict(spec: str, pairs):
    out = run_dir(spec)
    ids = {json.loads(l)["id"] for l in (out / "flags.jsonl").read_text(encoding="utf-8").splitlines()}
    path = out / "verdicts.json"
    verdicts = read(path) if path.exists() else {}
    for pair in pairs:
        fid, _, verdict = pair.partition("=")
        if fid not in ids or verdict not in verdicts_allowed():
            sys.exit(f"{pair}: expected <flag id from flags.jsonl>=<{'|'.join(verdicts_allowed())}>")
        verdicts[fid] = verdict
    write(path, dict(sorted(verdicts.items())))
    print(f"{len(verdicts)} verdicts in {rel(path)}")


def fix_of(f: dict, rec: dict):
    """The tagger's side of a flag judged label_error, as (old layer, old item, new layer, new item, change), or
    None when the fix needs writing by hand: more than one difference, a new first label, or a kind
    change whose positions differ."""
    s, a = f["stored"], f["tagger"]
    if not s or not a:
        return None
    layer = LAYERS[s["layer"]]
    old = next(x for x in rec[layer] if (x["start"], x["end"]) == (s["start"], s["end"]))
    if f["type"] == "attribute" and layer == "spans" and not f["note"]:
        new = {k: v for k, v in old.items() if k != "owner"}
        new["disclosed"] = a["disclosed"]
        if a["owner"] == "org":
            new["owner"] = "org"
        change = "; ".join(f"{k} {x} → {y}" for k, x, y in (
            ("disclosed", str(s["disclosed"]).lower(), str(a["disclosed"]).lower()),
            ("owner", s["owner"], a["owner"])) if x != y)
    elif f["type"] == "label" and layer == "spans" and a["layer"] == "pii" and not f["note"] \
            and a["labels"][0] == old["label"]:
        new = {k: v for k, v in old.items() if k != "alt_labels"}
        if a["labels"][1:]:
            new["alt_labels"] = a["labels"][1:]
        change = f"labels {'+'.join(labels_of(old))} → {'+'.join(a['labels'])}"
    elif f["type"] == "kind" and a["layer"] == "secret" and (a["start"], a["end"]) == (s["start"], s["end"]):
        new = {"start": old["start"], "end": old["end"], "text": old["text"], "kind": a["kind"]}
        return layer, old, "secrets", new, f"{'NEG' if layer == 'negatives' else layer}:{old.get('kind', old.get('label'))} → SECRET:{a['kind']}"
    else:
        return None
    new["tier"] = "org" if new.get("owner") == "org" else V.TIER.get(new["label"], "basic")
    return layer, old, "spans", new, change


def apply_fixes(rec: dict, fixes: list) -> dict:
    """A copy of the record with the fixes applied; raises if a fix's old item is not in the record. A fix
    on layer `record` sets top-level fields, `axes.<name>` for an axis, after checking their old values."""
    rec = copy.deepcopy(rec)
    for x in fixes:
        old = {k: v for k, v in x["old"].items() if k != "layer"}
        new = {k: v for k, v in x["new"].items() if k != "layer"}
        if x["old"]["layer"] == "record":
            for key, value in old.items():
                *path, last = key.split(".")
                where = rec
                for part in path:
                    where = where[part]
                if where[last] != value:
                    raise ValueError(f"{x['source']}: {key} of {rec['id']} is {where[last]!r}, not {value!r}")
                where[last] = new[key]
            continue
        items = rec[x["old"]["layer"]]
        if old not in items:
            raise ValueError(f"{x['source']}: {x['old']['layer']} item {old['text']!r} is not in {rec['id']} as recorded")
        items.remove(old)
        rec[x["new"]["layer"]].append(new)
        rec[x["new"]["layer"]].sort(key=lambda i: (i["start"], i["end"]))
    return rec


def cmd_fixes(spec: str):
    """Writes the run's label_error verdicts into dataset/review/label_fixes.jsonl, replacing the entries
    an earlier call wrote for this run and keeping every other, then checks the whole file."""
    out = run_dir(spec)
    run = spec
    flags = {f["id"]: f for f in map(json.loads, (out / "flags.jsonl").read_text(encoding="utf-8").splitlines())}
    verdicts = read(out / "verdicts.json") if (out / "verdicts.json").exists() else {}
    notes = read(out / "notes.json") if (out / "notes.json").exists() else {}
    by_id = records_by_id()
    entries, by_hand = [], []
    for fid, verdict in sorted(verdicts.items()):
        if verdict != "label_error":
            continue
        f = flags[fid]
        fix = fix_of(f, by_id[f["record_id"]]["record"])
        if not fix:
            by_hand.append(fid)
            continue
        layer, old, new_layer, new, change = fix
        entries.append({"record_id": f["record_id"], "axis_card_id": f["axis_card_id"], "split": f["split"],
                        "writer": f["writer"], "old": {"layer": layer, **old}, "new": {"layer": new_layer, **new},
                        "change": change, "reason": notes.get(fid, "blind re-tag disagreement judged a label error"),
                        "source": f"retag_{run} {fid}", "date": W.now().date().isoformat()})
    groups = collections.defaultdict(list)
    for x in entries:
        groups[x["record_id"]].append(x)
    for rid, xs in groups.items():  # a record the fixes leave with no disclosed span becomes a PII-free one
        rec = by_id[rid]["record"]
        fixed = apply_fixes(rec, xs)
        if rec["has_pii"] and not any(sp["disclosed"] for sp in fixed["spans"]):
            entries.append({**{k: xs[0][k] for k in ("record_id", "axis_card_id", "split", "writer")},
                            "old": {"layer": "record", "has_pii": True, "axes.density": rec["axes"]["density"]},
                            "new": {"layer": "record", "has_pii": False, "axes.density": "zero"},
                            "change": f"has_pii true → false; density {rec['axes']['density']} → zero",
                            "reason": "the fixes above leave no disclosed value, so the record is PII-free and its "
                                      "value-shaped strings are look-alikes (validator V10)",
                            "source": f"retag_{run} {rid}", "date": W.now().date().isoformat()})
    kept = [json.loads(l) for l in FIXES.read_text(encoding="utf-8").splitlines()] if FIXES.exists() else []
    kept = [x for x in kept if not x.get("source", "").startswith(f"retag_{run} ")]
    FIXES.parent.mkdir(parents=True, exist_ok=True)
    with FIXES.open("w", encoding="utf-8") as fh:
        for x in kept + entries:
            fh.write(json.dumps(x, ensure_ascii=False) + "\n")
    print(f"{len(entries)} fixes from run {run} written to {rel(FIXES)} ({len(kept)} other entries kept)")
    if by_hand:
        print("label errors that need a fix written by hand:", ", ".join(by_hand))
    check_fixes()


def check_fixes():
    """Every fix in label_fixes.jsonl must find its old item in the current record, and the fixed record
    must not fail a validator check that the unfixed one passed."""
    fixes = [json.loads(l) for l in FIXES.read_text(encoding="utf-8").splitlines()]
    by_id = records_by_id()
    groups = collections.defaultdict(list)
    for x in fixes:
        groups[x["record_id"]].append(x)
    schema = json.loads((V.ROOT / "schema" / "record.schema.json").read_text(encoding="utf-8"))
    sv = __import__("jsonschema").Draft202012Validator(schema)
    personas = {p["persona_id"]: p for plan in PLAN_OF.values() if (plan / "personas.json").exists()
                for p in read(plan / "personas.json")}
    new_issues = []
    for rid, xs in groups.items():
        if rid not in by_id:
            sys.exit(f"{xs[0]['source']}: record {rid} is not in the release")
        rec = by_id[rid]["record"]
        fixed = apply_fixes(rec, xs)
        pers = personas.get(rec.get("persona_id"))
        hh = [personas[r["persona_id"]] for r in (pers or {}).get("relations", []) if r["persona_id"] in personas]
        pack = pack_of(rec["provenance"]["axis_card_id"]) or None
        before = {(l, c) for l, c, _ in V.validate_record(rec, pers, sv, pack=pack, household=hh)}
        after = V.validate_record(fixed, pers, sv, pack=pack, household=hh)
        new_issues += [f"{rid}: {l} {c} {m}" for l, c, m in after if (l, c) not in before]
    print(f"label_fixes.jsonl: {len(fixes)} fixes on {len(groups)} records apply cleanly; "
          f"{len(new_issues)} validator issues the fixes introduce")
    for i in new_issues:
        print("  ", i)


def pct(a, b) -> str:
    return f"{100 * a / b:.1f}%" if b else "n/a"


def cmd_report(spec: str):
    out, plan = run_dir(spec), load_plan(spec)
    run = spec
    if not (work_dir(out) / "diff.json").exists():
        sys.exit(f"no comparison yet: python3 dataset/tools/retag.py diff {spec}")
    stats = read(work_dir(out) / "diff.json")
    flags = [json.loads(l) for l in (out / "flags.jsonl").read_text(encoding="utf-8").splitlines()]
    verdicts = read(out / "verdicts.json") if (out / "verdicts.json").exists() else {}
    metas = [read(p) for p in sorted((out / "meta").glob("b*.json"))] if (out / "meta").exists() else []
    ran = list(metas)
    metas = [m for m in metas if "after" in m]
    points = sum(m["before"] - m["after"] for m in metas)
    words = sum(m["words"] for m in metas)
    pool = candidates(pending_ok=True)
    all_words = sum(len(c["record"]["text"].split()) for c in pool)
    rate = 1000 * points / words if words else None
    done = sum((out / "responses" / f"{b['name']}.json").exists() for b in plan["batches"])
    L = [f"# Re-tag run `{spec}`: {plan['model']} at {plan['effort']}", "",
         f"{done} of {len(plan['batches'])} batches answered; {stats['answered']} of {plan['n']} records "
         f"({stats['words']:,} words) compared with the stored labels.", "", "## Cost", ""]
    if metas:
        L.append(f"{points} points of the five-hour balance for {words:,} words in {len(metas)} batches: "
                 f"{rate:.2f} points per 1,000 words (balance readings are whole points, so a small run is coarse). "
                 f"All {len(pool):,} records ({all_words:,} words) would take about {rate * all_words / 1000:.0f} points.")
        problems = [p for m in metas for p in m.get("problems", [])]
        L.append(f"Session logs: {'all confirmed' if not problems else '; '.join(problems)}.")
    elif ran:
        problems = [p for m in ran for p in m.get("problems", [])]
        L.append(f"{len(ran)} batches ran in Claude Code subagents ({sum(m['words'] for m in ran):,} words); their "
                 "usage is Claude usage, which this tool does not meter.")
        L.append(f"Subagent transcripts: {'all confirmed' if not problems else '; '.join(problems)}.")
    else:
        L.append("No batch has run yet.")
    unl = stats["unlocated"]
    L += ["", "## Values listed", "",
          f"{stats['listed']} listed, {len(unl)} not located ({pct(len(unl), stats['listed'])})."]
    L += [f"- {u['key']}: `{u['surface']}` ({'+'.join(u.get('labels', [])) or 'SECRET:' + u.get('kind', '')}): {u['why']}" for u in unl[:20]]
    sp = stats["spans"]
    L += ["", "## Agreement with the stored labels", "",
          f"Where a stored label is right, this is {T['name']}'s recall on it. Same labels is strict: the whole "
          f"label set must match, so a two-label value that {T['name']} gives one label misses it. Same primary "
          "compares the first label only.", "",
          f"| Stored label | Spans | Found by {T['name']} | Same labels | Same primary | Same owner and disclosed |",
          "|---|---:|---:|---:|---:|---:|"]
    by_label = collections.defaultdict(list)
    for s in sp:
        by_label[s["labels"]].append(s)
    for lab, xs in sorted(by_label.items(), key=lambda kv: -len(kv[1])) + [("**All**", sp)]:
        L.append(f"| {lab} | {len(xs)} | {pct(sum(x['found'] for x in xs), len(xs))} | "
                 f"{pct(sum(x['same_labels'] for x in xs), len(xs))} | {pct(sum(x['same_primary'] for x in xs), len(xs))} | "
                 f"{pct(sum(x['same_attrs'] for x in xs), len(xs))} |")
    L += ["", "| Writer | Spans | Found | Same labels | Secrets | Secrets found |", "|---|---:|---:|---:|---:|---:|"]
    for w in plan.get("writers", T["writers"]):
        xs, ss = [x for x in sp if x["writer"] == w], [x for x in stats["secrets"] if x["writer"] == w]
        L.append(f"| {w} | {len(xs)} | {pct(sum(x['found'] for x in xs), len(xs))} | "
                 f"{pct(sum(x['same_labels'] for x in xs), len(xs))} | {len(ss)} | {pct(sum(x['found'] for x in ss), len(ss))} |")
    types = ("tagger_only", "stored_only", "label", "boundary", "attribute", "kind")
    L += ["", "## Flags", "",
          "Dismissed and ambiguous flags are closed by rule and go to nobody; the verdict columns count open flags.", "",
          f"| Type | Open | Dismissed by rule | Ambiguous by rule | label_error | {TAG}_error | unclear |",
          "|---|---:|---:|---:|---:|---:|---:|"]
    for t in types + ("**All**",):
        fs = [f for f in flags if t == "**All**" or f["type"] == t]
        v = collections.Counter(verdicts.get(f["id"]) for f in fs if f["status"] == "open")
        L.append(f"| {t} | {sum(f['status'] == 'open' for f in fs)} | {sum(f['status'] == 'dismissed' for f in fs)} | "
                 f"{sum(f['status'] == 'ambiguous' for f in fs)} | {v['label_error']} | {v[TAG + '_error']} | {v['unclear']} |")
    reasons = collections.Counter((f["status"], f["reason"]) for f in flags if f["status"] != "open")
    L += [""] + [f"- {n} {status}: {reason}." for (status, reason), n in reasons.most_common()]
    opened = [f for f in flags if f["status"] == "open"]
    judged = [f for f in opened if f["id"] in verdicts]
    errors = sum(verdicts[f["id"]] == "label_error" for f in judged)
    share = stats["flagged_records"] / stats["answered"] if stats["answered"] else 0
    L += ["", "## Go / no-go", "",
          f"- Values not located: {pct(len(unl), stats['listed'])}; "
          + ("within" if len(unl) <= UNLOCATED_SHARE * stats["listed"] else "over") + f" the {UNLOCATED_SHARE:.0%} limit.",
          f"- Records with an open flag: {stats['flagged_records']} of {stats['answered']}, {share:.0%}; "
          + (f"within the {FLAGGED_SHARE:.0%} limit." if share <= FLAGGED_SHARE else
             f"over the {FLAGGED_SHARE:.0%} limit: tighten the comparison before anyone reviews."),
          f"- Open flags per record: {len(opened) / stats['answered']:.2f}." if stats["answered"] else "- Open flags per record: n/a.",
          f"- Ambiguous labels (a partial value with no keyword): {sum(f['status'] == 'ambiguous' for f in flags)}; "
          "a known limit for the dataset card.",
          f"- Verdicts: {len(judged)} of {len(opened)} open flags judged; {errors} label errors"
          + (f" ({errors / len(judged):.0%} of those judged)." if judged else "."),
          (f"- Cost of all {len(pool):,} records: about {rate * all_words / 1000:.0f} points of the five-hour balance."
           if metas else "- Cost: Claude usage, not metered by this tool." if ran else "- Cost: not measured yet.")]
    if FIXES.exists():
        mine = [json.loads(l) for l in FIXES.read_text(encoding="utf-8").splitlines()]
        mine = [x for x in mine if x.get("source", "").startswith(f"retag_{run} ")]
        L.append(f"- Label fixes from this run in {rel(FIXES)}: {len(mine)} on "
                 f"{len({x['record_id'] for x in mine})} records.")
    (out / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main(argv):
    opts = dict(a[2:].partition("=")[::2] for a in argv[2:] if a.startswith("--"))
    args = [a for a in argv[2:] if not a.startswith("--")]
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "plan" and len(args) == 1:
        return cmd_plan(args[0], opts.get("n", "50"), int(opts.get("seed", 1)), opts.get("skip", ""))
    if cmd == "run" and len(args) == 1:
        return cmd_run(args[0], "wait" in opts)
    if cmd == "diff" and len(args) == 1:
        return cmd_diff(args[0])
    if cmd == "verdict" and len(args) >= 2:
        return cmd_verdict(args[0], args[1:])
    if cmd == "report" and len(args) == 1:
        return cmd_report(args[0])
    if cmd == "fixes" and len(args) == 1:
        return cmd_fixes(args[0])
    if cmd == "agent" and not args:
        return cmd_agent()
    if cmd == "launch" and len(args) == 1:
        return cmd_launch(args[0])
    if cmd == "collect" and len(args) == 1:
        return cmd_collect(args[0])
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
