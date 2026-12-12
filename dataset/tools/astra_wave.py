#!/usr/bin/env python3
"""Astra waves, one command per step (dataset/seed/ASTRA_RUNBOOK.md, WAVE_PLAN.md §10.4 and §9.2).

    python3 dataset/tools/astra_wave.py preflight <first> <last> [--plan=topup2]
    python3 dataset/tools/astra_wave.py run <first> <last> [--allowance=N] [--plan=topup2]
    python3 dataset/tools/astra_wave.py review <n> [<n> ...] [--plan=topup2]
    python3 dataset/tools/astra_wave.py notes <n> <card>=<note> [<card>=<note> ...] [--force] [--plan=topup2]
    python3 dataset/tools/astra_wave.py retry <n> <card> <feedback> [--plan=topup2]
    python3 dataset/tools/astra_wave.py close <first> <last> [--plan=topup2]

--plan picks the track: the fill (default; dataset/fill, batches astra_fill_NNN) or the second top-up
(topup2; dataset/topup2, batches astra_topup2_NNN, GPT-6.3 Astra at high). Every command below works the
same on either; a track's cost estimate falls back to the fill's last batches until it has its own.

preflight  Batch files present, outputs not yet written, prompt v3 current, the batches' model and effort,
           the five-hour balance, the allowance, the expected cost per batch (mean drop of the 14 batches
           before) and how many batches fit in this window. A wave larger than the window starts anyway
           and finishes after the reset; preflight says stop only when not one batch fits.
run        For each batch in order: quota gate (balance minus allowance must stay at or above the 10%
           reserve), a fresh `codex exec` session on the batch's model and effort with the rendered seed
           prompt, `wave_check.py check`, a check of the session log (prompt, batch, model, effort), the balance
           after, and the batch audit (secrets, look-alikes, dual roles, tier B context, structure).
           Prints a few lines per batch. Stops with exit status 2 at the first batch that needs review
           (a fatal line, a warning or an audit problem) and 3 at a quota hold. Batches already closed
           are skipped, so `run <next> <last>` resumes.
review     Per card of each batch: axes, persona, tagged text, spans and value pack, for the reviewer
           notes.
notes      Writes <folder>/astra_fill_<n>.notes.md from one note per card; every card of the batch
           must have one.
retry      Same-session retry of one card (§10.5: two rounds; then stop and report), merged into the
           batch with `wave_check.py merge`, then checked again.
close      Once per wave: `wave_check.py check` over the range, the wave's audit totals, a rebuild of
           astra_fill_001..<last> from raw JSON, the structured values the wave shares with other
           personas across the release on disk, release counts, the coverage projection and the
           balance table for wave_report.md.

Each batch's model is the one its cards are assigned to in dataset/fill/assignments.json, and the model
sets the effort (EFFORTS): GPT-6.2 Astra at xhigh wrote astra_fill_001-085; GPT-6.3 Astra at high writes
astra_fill_086-120 (switched 2026-12-12). Records, record ids, checks and the rebuild follow the batch's model.

Run every command from anywhere; paths resolve from this file. Run logs, balances and session ids go
to .astra_runs/ (ignored by git). Keep the runbook out of AGENTS.md: Codex loads AGENTS.md into every
session started in the repository, the generator sessions included.
"""
import collections
import csv
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
DS = ROOT / "dataset"
PLAN = DS / "fill"
SERIES = "astra_fill"
TRACKS = {"fill": (DS / "fill", "astra_fill"), "topup2": (DS / "topup2", "astra_topup2")}  # --plan=<track>
SEED_PROMPT = DS / "prompts" / "rendered" / "seed_system_prompt.txt"
RUNS = ROOT / ".astra_runs"
SESSIONS = Path.home() / ".codex" / "sessions"
EFFORTS = {"gpt-6.2-astra": "xhigh", "gpt-6.3-astra": "high"}  # the Astra models of the fill plan, and their effort
ALLOWANCE, RESERVE, COST_LOOKBACK = 8, 10, 14
TZ = ZoneInfo("Asia/Ho_Chi_Minh")
WAVE_CHECK = [sys.executable, str(DS / "tools" / "wave_check.py")]
VIPII = [sys.executable, str(DS / "tools" / "vipii.py")]
APP_CODEX = "/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex"
TIER_B = set("BANK_ACCOUNT DATE_OF_BIRTH PASSPORT DRIVER_LICENSE LICENSE_PLATE TAX_CODE SOCIAL_INSURANCE "
             "HEALTH_INSURANCE OLD_NATIONAL_ID".split())


# ---------------------------------------------------------------- plan, files, balance

def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


_cache = {}


def plan(key: str):
    if key not in _cache:
        if key == "cards":
            _cache[key] = {c["axis_card_id"]: c for c in read(PLAN / "cards.json")}
        elif key == "packs":
            _cache[key] = read(PLAN / "packs.json")
        elif key == "assign":
            _cache[key] = read(PLAN / "assignments.json")
    return _cache[key]


def use_track(track: str):
    """Point the commands at a track's plan and batch series: the fill (default) or the second top-up."""
    global PLAN, SERIES
    if track not in TRACKS:
        sys.exit(f"--plan={track}: one of {', '.join(TRACKS)}")
    PLAN, SERIES = TRACKS[track]


def name(n: int) -> str:
    return f"{SERIES}_{n:03d}"


def run_file(stem: str) -> Path:
    """A wave-level file in .astra_runs/, prefixed with the track for a track other than the fill."""
    return RUNS / (stem if SERIES == "astra_fill" else f"{SERIES}_{stem}")


def batch_file(n: int) -> Path:
    return PLAN / "batches" / f"{name(n)}.txt"


def generator(n: int) -> tuple:
    """(model, effort) of a batch: the model its cards are assigned to in the fill plan, at that model's effort."""
    models = {a["model"] for a in plan("assign") if a["batch"] == name(n)}
    if len(models) != 1 or not models <= EFFORTS.keys():
        sys.exit(f"{name(n)}: assigned to {sorted(models) or 'no model'}; expected one of {', '.join(EFFORTS)}")
    model = models.pop()
    return model, EFFORTS[model]


def codex_flags(n: int) -> list:
    model, effort = generator(n)
    return ["-m", model, "-c", f'model_reasoning_effort="{effort}"',
            "-c", "model_instructions_file=" + json.dumps(str(SEED_PROMPT)),
            "-c", "features.apps=false", "-c", 'web_search="disabled"',
            "-c", "features.multi_agent=false", "-c", "features.shell_tool=false"]


def batch_cards(n: int) -> list:
    return re.findall(r"^### Item (\S+)", batch_file(n).read_text(encoding="utf-8"), re.M)


def output_of(n: int):
    found = sorted(ROOT.glob(f"Astra*/{name(n)}.json"))
    if len(found) > 1:
        sys.exit(f"{name(n)}: two outputs on disk: {', '.join(str(f.relative_to(ROOT)) for f in found)}")
    return found[0] if found else None


def now() -> datetime:
    return datetime.now(TZ)


def meta_path(stem: str) -> Path:
    return RUNS / f"{stem}.meta.json"


def load_meta(stem: str) -> dict:
    p = meta_path(stem)
    return read(p) if p.exists() else {}


def save_meta(stem: str, meta: dict):
    RUNS.mkdir(exist_ok=True)
    meta_path(stem).write_text(json.dumps(meta, indent=2), encoding="utf-8")


def codex() -> str:
    """The Codex CLI: $CODEX_BIN, else `codex` on PATH, else the copy inside the ChatGPT app."""
    for candidate in (os.environ.get("CODEX_BIN"), shutil.which("codex"), APP_CODEX):
        if candidate and Path(candidate).is_file():
            return candidate
    sys.exit("codex CLI not found: set CODEX_BIN")


def read_balance():
    """Percent of the shared five-hour window still available, and its reset time (ICT)."""
    proc = subprocess.Popen([codex(), "app-server", "--listen", "stdio://"], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)

    def send(data):
        print(json.dumps(data), file=proc.stdin, flush=True)

    def recv(request_id):
        for line in proc.stdout:
            obj = json.loads(line)
            if obj.get("id") == request_id:
                if "error" in obj:
                    raise RuntimeError(obj["error"].get("message", "rate limit query failed"))
                return obj["result"]
        raise RuntimeError("rate limit client closed")

    try:
        send({"id": 1, "method": "initialize", "params": {"clientInfo": {"name": "fill_quota_check", "version": "1"}}})
        recv(1)
        send({"method": "initialized", "params": {}})
        send({"id": 2, "method": "account/rateLimits/read", "params": {}})
        window = recv(2)["rateLimits"]["primary"]
        assert window["windowDurationMins"] == 300, window
        return 100 - window["usedPercent"], datetime.fromtimestamp(window["resetsAt"], TZ)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def drops_before(n: int, count: int) -> list:
    """Balance drops (points) of the last `count` batches before this one that recorded both readings; on
    another track, the fill's last batches after the track's own."""
    stems = [name(k) for k in range(n - 1, 0, -1)]
    if SERIES != "astra_fill":
        stems += [f"astra_fill_{k:03d}" for k in range(999, 0, -1)]
    drops = []
    for stem in stems:
        if len(drops) == count:
            break
        if "after" in (m := load_meta(stem)) and "before" in m:
            drops.append(m["before"] - m["after"])
    return drops


def allowance_before(n: int, floor: int = ALLOWANCE) -> int:
    """The 8-point allowance, raised to the largest drop among the seven batches before this one."""
    return max([floor] + drops_before(n, 7))


def cost_before(n: int) -> int:
    """Expected points per batch: the mean drop of the COST_LOOKBACK batches before this one, rounded up."""
    drops = drops_before(n, COST_LOOKBACK)
    return math.ceil(sum(drops) / len(drops)) if drops else ALLOWANCE


def opening_needed(batches: int, cost: int, allowance: int) -> int:
    """Balance a range needs at its first launch: the last launch must still clear allowance plus reserve."""
    return (batches - 1) * cost + allowance + RESERVE if batches else 0


def run_cmd(cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, **kw)


def compact_check(text: str) -> str:
    """wave_check output without the notes echo at its end."""
    return text.split("\n== Subagent notes")[0].rstrip()


# ---------------------------------------------------------------- per-batch steps

def generate(n: int, allowance: int) -> dict:
    stem = name(n)
    cards = batch_cards(n)
    opening, reset = read_balance()
    if opening - allowance < RESERVE:
        print(f"QUOTA HOLD before {stem}: {opening}% available, allowance {allowance}, reserve {RESERVE}%; "
              f"resets {reset:%Y-%m-%d %H:%M:%S} ICT. Stop; relaunching this wave after the reset resumes at "
              f"{stem}.", flush=True)
        sys.exit(3)
    model, effort = generator(n)
    meta = {"before": opening, "reset_before": reset.isoformat(), "started": now().isoformat(),
            "model": model, "effort": effort}
    save_meta(stem, meta)
    out = ROOT / f"Astra{now():%Y%m%d}" / f"{stem}.json"
    out.parent.mkdir(exist_ok=True)
    response, events, stderr = (RUNS / f"{stem}.{s}" for s in ("response.json", "events.jsonl", "stderr"))
    cmd = [codex(), "-a", "never", "exec", "--ignore-user-config", *codex_flags(n),
           "--sandbox", "read-only", "--json", "-o", str(response), "-"]
    with events.open("w") as ev, stderr.open("w") as err:
        proc = subprocess.run(cmd, cwd=ROOT, input=batch_file(n).read_text(encoding="utf-8"), text=True,
                              stdout=ev, stderr=err)
    for line in events.read_text().splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "thread.started":
            meta["session"] = event["thread_id"]
        if event.get("type") == "error":
            print("codex error:", str(event.get("message", ""))[:300], flush=True)
    save_meta(stem, meta)
    if proc.returncode:
        sys.exit(f"{stem}: codex exited {proc.returncode}; see {stderr.relative_to(ROOT)}")
    content = response.read_text(encoding="utf-8")
    records = json.loads(content)
    if set(records) != {"records"} or len(records["records"]) != len(cards) or not meta.get("session"):
        sys.exit(f"{stem}: expected {{records: [{len(cards)} records]}} and a session id; see {response.relative_to(ROOT)}")
    with out.open("x", encoding="utf-8") as f:
        f.write(content.rstrip() + "\n")
    print(f"{stem}: generated by {model} at {effort} -> {out.relative_to(ROOT)}, session {meta['session']}, "
          f"opening {opening}%", flush=True)
    return meta


def check(n: int, save_as: str = None):
    """wave_check.py check for one batch. Returns (returncode, compact text, has warnings)."""
    out = output_of(n)
    res = run_cmd(WAVE_CHECK + ["check", out.parent.name, str(n), str(n), f"--plan={PLAN.relative_to(ROOT)}",
                                f"--model={generator(n)[0]}"])
    text = res.stdout + res.stderr
    RUNS.mkdir(exist_ok=True)
    (RUNS / f"{save_as or name(n)}.check.txt").write_text(text, encoding="utf-8")
    return res.returncode, compact_check(text), "== Warnings" in res.stdout


def verify_session(n: int, meta: dict) -> list:
    """The generator's session log carries the rendered seed prompt, the batch, and the batch's model and effort."""
    files = list(SESSIONS.glob(f"*/*/*/*{meta.get('session')}*.jsonl"))
    if len(files) != 1:
        return [f"session log for {meta.get('session')}: {len(files)} files found"]
    seed = SEED_PROMPT.read_text(encoding="utf-8").strip()
    prompt = batch_file(n).read_text(encoding="utf-8").strip()
    events = [json.loads(line) for line in files[0].read_text(encoding="utf-8").splitlines()]
    problems = []
    if not any(seed in ((e["payload"].get("base_instructions") or {}).get("text") or "")
               for e in events if e["type"] == "session_meta"):
        problems.append("session log: base instructions are not the rendered seed prompt")
    if not any(e["payload"].get("role") == "user" and any(prompt in (c.get("text") or "") for c in e["payload"].get("content") or [])
               for e in events if e["type"] == "response_item"):
        problems.append("session log: the batch file is not the user message")
    ctx = [e["payload"] for e in events if e["type"] == "turn_context"]
    if not ctx or not all((c.get("model"), c.get("effort")) == generator(n) for c in ctx):
        problems.append(f"session log: model/effort {[(c.get('model'), c.get('effort')) for c in ctx]}")
    return problems


def audit(numbers) -> dict:
    """Secrets, look-alikes, dual roles, tier B context and structure of the converted records."""
    cards, packs = plan("cards"), plan("packs")
    assign = {a["axis_card_id"]: a for a in plan("assign")}
    try:
        from jsonschema import Draft202012Validator
        validator = Draft202012Validator(read(DS / "schema" / "record.schema.json"))
    except ImportError:
        validator = None
    A = {"totals": collections.Counter(), "ctx": collections.Counter(), "ctx_free": collections.Counter(),
         "problems": [], "csv": []}
    canon = lambda kind, value: value.replace(" ", "") if kind == "otp" else value
    for n in numbers:
        out = output_of(n)
        records = [json.loads(line) for line in out.with_suffix(".jsonl").read_text(encoding="utf-8").splitlines()]
        if [r["provenance"]["axis_card_id"] for r in records] != batch_cards(n):
            A["problems"].append(f"{name(n)}: records not in batch order")
            continue
        for rec in records:
            cid, pv, text = rec["provenance"]["axis_card_id"], rec["provenance"], rec["text"]
            card, pack, a = cards[cid], packs[cid], assign[cid]
            bad = lambda msg: A["problems"].append(f"{name(n)} {cid}: {msg}")
            if validator is not None:
                for err in validator.iter_errors(rec):
                    bad(f"record schema: {err.message[:150]}")
            model, effort = generator(n)
            want = dict(stage="seed", model=model, effort=effort, prompt_version="v3", batch_id=name(n),
                        axis_card_id=cid, value_pack_id=pack.get("value_pack_id"))
            if pv != want:
                bad(f"provenance {pv}")
            if rec["persona_id"] != a["persona_id"]:
                bad(f"persona {rec['persona_id']} != {a['persona_id']}")
            if any(rec["axes"][k] != card[k] for k in rec["axes"]):
                bad("axes differ from the card")
            got = {(s["kind"], canon(s["kind"], s["text"])) for s in rec["secrets"]}
            if got != set(pack.get("SECRETS", {}).items()):
                bad(f"secrets {sorted(got)} != pack {sorted(pack.get('SECRETS', {}).items())}")
            for kind, value in pack.get("SECRETS", {}).items():
                pattern = " *".join(map(re.escape, value)) if kind == "otp" else re.escape(value)
                where = {m.span() for m in re.finditer(r"(?<!\w)" + pattern + r"(?!\w)", text)}
                tagged = {(s["start"], s["end"]) for s in rec["secrets"] if s["kind"] == kind and canon(kind, s["text"]) == value}
                if where != tagged:
                    bad(f"secret {kind}: {len(where)} mentions in text, {len(tagged)} tagged")
            for c in pack.get("CONFUSABLES", []):
                if not any(x["kind"] == c["kind"] and x["text"] == c["value"] and c["shape"] in x.get("confusable_with", [])
                           for x in rec["negatives"]):
                    bad(f"look-alike {c['value']} ({c['kind']}, shaped {c['shape']}) missing")
            for label in ("TAX_CODE", "SOCIAL_INSURANCE"):
                value = pack.get(label, "")
                if re.fullmatch(r"\d{12}", value):
                    dual = [s for s in rec["spans"] if s.get("normalized", s["text"]) == value
                            and s["label"] == "NATIONAL_ID" and label in s.get("alt_labels", [])]
                    if not dual:
                        bad(f"dual role NATIONAL_ID+{label} not tagged")
                    A["totals"]["dual_role_packs"] += 1
            by_ctx = collections.Counter(s["ctx"] for s in rec["spans"]
                                         if "ctx" in s and TIER_B & {s["label"], *s.get("alt_labels", [])})
            A["ctx"].update(by_ctx)
            if card["ctx_kw"] == "none":
                A["ctx_free"].update(by_ctx)
                A["totals"]["ctx_none_cards"] += 1
            # structure
            if card["density"] == "zero":
                A["totals"]["zero_density"] += 1
                if any(s["disclosed"] for s in rec["spans"]):
                    bad("zero-density card with a disclosed PII span")
            if card.get("disclosed_example"):
                A["totals"]["disclosed_examples"] += 1
                if all(s["disclosed"] for s in rec["spans"]):
                    bad("disclosed_example card without a disclosed: false span")
            if card["fmt"] == "json":
                A["totals"]["json"] += 1
                try:
                    if not isinstance(json.loads(text), (dict, list)):
                        bad("json record is not an object or array")
                except ValueError as e:
                    bad(f"json record does not parse: {e}")
            if card["fmt"] == "table_csv":
                A["totals"]["table_csv"] += 1
                try:
                    rows = list(csv.reader(io.StringIO(text), strict=True))
                    if len(rows) < 2 or len(rows[0]) < 2 or any(len(r) != len(rows[0]) for r in rows):
                        bad(f"CSV row widths {[len(r) for r in rows]}")
                    else:
                        A["csv"].append(f"{cid}: header and {len(rows) - 1} data rows, {len(rows[0])} fields")
                except csv.Error as e:
                    bad(f"CSV does not parse: {e}")
            for coll in ("spans", "secrets", "negatives"):
                if any(s["text"] != text[s["start"]:s["end"]] for s in rec[coll]):
                    bad(f"{coll}: an offset does not match its text")
            A["totals"].update(records=1, confusable_cards=bool(pack.get("CONFUSABLES")),
                               confusables=len(pack.get("CONFUSABLES", [])),
                               required_secrets=len(pack.get("SECRETS", {})), secret_mentions=len(rec["secrets"]))
    return A


def audit_line(A: dict) -> str:
    t = A["totals"]
    return (f"audit: {t['records']} records; {t['required_secrets']} required secrets ({t['secret_mentions']} tagged "
            f"mentions); {t['confusables']} look-alikes on {t['confusable_cards']} cards; {t['dual_role_packs']} dual "
            f"roles; tier B ctx all {dict(A['ctx'])}, on {t['ctx_none_cards']} keyword-free cards {dict(A['ctx_free'])}; "
            f"zero-density {t['zero_density']}, disclosed examples {t['disclosed_examples']}, json {t['json']}, "
            f"csv {t['table_csv']}; problems {len(A['problems'])}")


def close_batch(n: int, meta: dict) -> list:
    problems = verify_session(n, meta)
    after, reset = read_balance()
    meta.update(after=after, reset_after=reset.isoformat())
    save_meta(name(n), meta)
    print(f"{name(n)}: balance {meta['before']}% -> {after}% (reset {reset:%H:%M:%S} ICT)", flush=True)
    return problems


def check_line(n: int, stem: str = None):
    """The batch's line of a saved check: the first check (stem given) or the latest, after any retry."""
    stems = [stem] if stem else [f"{name(n)}_r{k}" for k in (2, 1)] + [name(n)]
    for st in stems:
        f = RUNS / f"{st}.check.txt"
        if f.exists():
            m = re.search(rf"^{name(n)}: (\d+)/(\d+) pass, (\d+) failing, (\d+) warnings", f.read_text(encoding="utf-8"), re.M)
            if m:
                return tuple(map(int, m.groups()))
    return None


def batch_closed(n: int) -> bool:
    """Generated, checked and its balance recorded. A batch whose latest check fails is not closed."""
    line = check_line(n)
    return output_of(n) is not None and "after" in load_meta(name(n)) and line is not None and line[2] == 0


# ---------------------------------------------------------------- commands

def cmd_preflight(first: int, last: int):
    rng = range(first, last + 1)
    missing = [name(n) for n in rng if not batch_file(n).exists()]
    if missing:
        sys.exit(f"no batch file for {', '.join(missing)}")
    versions = read(DS / "seed" / "prompt_versions.json")
    if versions.get("current") != "v3" or not SEED_PROMPT.exists():
        sys.exit(f"prompt: current={versions.get('current')}, rendered prompt present={SEED_PROMPT.exists()}")
    done = [n for n in rng if output_of(n) is not None]
    todo = [n for n in rng if n not in done]
    cards = sum(len(batch_cards(n)) for n in rng)
    gens = list(dict.fromkeys(generator(n) for n in rng))
    print(f"{name(first)}-{name(last)}: {len(rng)} batches, {cards} cards, on "
          f"{', '.join(f'{m} at {e}' for m, e in gens)}; outputs already on disk: "
          f"{', '.join(name(n) + (' (closed)' if batch_closed(n) else ' (NOT closed)') for n in done) or 'none'}")
    opening, reset = read_balance()
    start = todo[0] if todo else first
    allowance, cost = allowance_before(start), cost_before(start)
    need = opening_needed(len(todo), cost, allowance)
    launches = (opening - allowance - RESERVE) // cost + 1 if opening - allowance >= RESERVE else 0
    print(f"balance {opening}% available, resets {reset:%Y-%m-%d %H:%M:%S} ICT; allowance {allowance}; "
          f"about {cost} points per batch (mean of the {COST_LOOKBACK} batches before, rounded up); "
          f"{len(todo)} to generate need an opening balance of about {need}% -> "
          + ("all fit in this window" if opening >= need else f"about {min(launches, len(todo))} fit now"))
    if opening >= need:
        print(f"next: python3 dataset/tools/astra_wave.py run {start} {last}")
    elif launches:
        print(f"next: python3 dataset/tools/astra_wave.py run {start} {last}; expect a quota hold after about "
              f"{launches} batches, then relaunch this wave after the reset at {reset:%H:%M} ICT to finish it")
    else:
        print(f"next: stop; relaunch this wave after the reset at {reset:%H:%M} ICT")


def cmd_run(first: int, last: int, allowance=None):
    for n in range(first, last + 1):
        stem = name(n)
        meta = load_meta(stem)
        if output_of(n) is not None and "after" in meta:
            line = check_line(n)
            if line is None or line[2]:
                print(f"{stem}: generated and closed, but its latest check fails: retry it "
                      f"(`retry {n} <card> <feedback>`) before running on", flush=True)
                sys.exit(2)
            print(f"{stem}: already closed ({line[0]}/{line[1]} pass, {line[3]} warnings already reported), skipped", flush=True)
            continue
        if output_of(n) is None:
            a = allowance or allowance_before(n)
            print(f"{stem}: generating ({len(batch_cards(n))} cards, allowance {a})", flush=True)
            meta = generate(n, a)
        else:
            if not meta.get("session"):
                sys.exit(f"{stem}: output on disk but no session id in {meta_path(stem).relative_to(ROOT)}")
            print(f"{stem}: output on disk, checking", flush=True)
        rc, text, warned = check(n)
        print(text, flush=True)
        problems = close_batch(n, meta)
        if rc == 0:
            A = audit([n])
            print(audit_line(A), flush=True)
            problems += A["problems"]
            for line in A["csv"]:
                print("  " + line)
        for p in problems:
            print("PROBLEM", p, flush=True)
        if rc or warned or problems:
            print(f"STOP: review {stem} (ASTRA_RUNBOOK.md, 'When run stops')", flush=True)
            sys.exit(2)
    print(f"DONE {name(first)}-{name(last)}", flush=True)


def cmd_review(numbers):
    cards, packs = plan("cards"), plan("packs")
    for n in numbers:
        out = output_of(n)
        if out is None:
            sys.exit(f"{name(n)}: no output on disk")
        raw = {r["axis_card_id"]: r for r in read(out)["records"]}
        persona = {}
        for block in batch_file(n).read_text(encoding="utf-8").split("### Item ")[1:]:
            m = re.search(r"^Persona \(use it exactly\):\n(\{.*\})$", block, re.M)
            if m:
                persona[block.split()[0]] = json.loads(m.group(1))
        print(f"===== {name(n)} ({out.parent.name})")
        for line in out.with_suffix(".jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            cid = r["provenance"]["axis_card_id"]
            c, p, pe = cards[cid], packs[cid], persona.get(cid, {})
            print(f"--- {cid} | {c['fmt']} {c['length']} ({len(r['text'].split())} words) | {c['domain']} {c['register']} "
                  f"| diacritics {c['diacritics']}, casing {c['casing']}, num {c['num_fmt']}, ctx_kw {c['ctx_kw']}, "
                  f"density {c['density']}, code_switch {c['code_switch']}")
            print("persona:", ", ".join(f"{k} {pe[k]}" for k in ("persona_id", "name", "birth_year", "occupation", "employer") if pe.get(k)))
            print(f"scenario: {c['scenario']}")
            print(raw[cid]["tagged_text"])
            print("PII:", [(s["label"], s["form"], s.get("alt_labels"), s.get("ctx"), s["disclosed"]) for s in r["spans"]])
            print("pack:", json.dumps({k: v for k, v in p.items() if k not in ("notes", "value_pack_id")}, ensure_ascii=False))


def cmd_notes(n: int, pairs, force=False):
    out = output_of(n)
    if out is None:
        sys.exit(f"{name(n)}: no output on disk")
    notes = {}
    for pair in pairs:
        cid, sep, note = pair.partition("=")
        if not sep or not note.strip():
            sys.exit(f"expected <card>=<note>, got {pair[:60]}")
        notes[cid.strip()] = " ".join(note.split()).replace("|", "\\|")
    cards = batch_cards(n)
    if sorted(notes) != sorted(cards):
        sys.exit(f"notes for {sorted(notes)}; the batch has {cards}")
    path = out.with_name(f"{name(n)}.notes.md")
    if path.exists() and not force:
        sys.exit(f"{path.relative_to(ROOT)} exists; pass --force to replace it")
    body = [f"# Reviewer notes for {name(n)}", "", "| Card | Annotation to review |", "|---|---|"]
    body += [f"| `{cid}` | {notes[cid]} |" for cid in cards]
    path.write_text("\n".join(body) + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")


def cmd_retry(n: int, card: str, feedback: str):
    stem = name(n)
    out = output_of(n)
    if out is None or card not in batch_cards(n):
        sys.exit(f"{stem}: no output on disk, or {card} is not in the batch")
    session = load_meta(stem).get("session")
    if not session:
        sys.exit(f"{stem}: no session id in {meta_path(stem).relative_to(ROOT)}")
    retries = out.parent / "retries"
    k = 1 + len(list(retries.glob(f"{stem}_r*.json")))
    if k > 2:
        sys.exit(f"{stem}: two same-session retries already made. Stop and report it in wave_report.md "
                 "(WAVE_PLAN.md §10.5); a rerun or replacement is planned by hand.")
    rstem = f"{stem}_r{k}"
    allowance = allowance_before(n)
    opening, reset = read_balance()
    if opening - allowance < RESERVE:
        print(f"QUOTA HOLD before {rstem}: {opening}% available; resets {reset:%Y-%m-%d %H:%M:%S} ICT", flush=True)
        sys.exit(3)
    meta = {"before": opening, "reset_before": reset.isoformat(), "session": session, "started": now().isoformat()}
    save_meta(rstem, meta)
    prompt = (f"Reviewer correction for {card}: {feedback} Return only that one corrected record, in full, in a "
              "records array. Preserve the rest of its wording, tags and attributes.")
    response, events, stderr = (RUNS / f"{rstem}.{s}" for s in ("response.json", "events.jsonl", "stderr"))
    cmd = [codex(), "-a", "never", "exec", "--ignore-user-config", "--sandbox", "read-only", *codex_flags(n),
           "resume", "--json", "-o", str(response), session, "-"]
    with events.open("w") as ev, stderr.open("w") as err:
        proc = subprocess.run(cmd, cwd=ROOT, input=prompt, text=True, stdout=ev, stderr=err)
    if proc.returncode:
        sys.exit(f"{rstem}: codex exited {proc.returncode}; see {stderr.relative_to(ROOT)}")
    if not any(json.loads(line).get("thread_id") == session for line in events.read_text().splitlines() if line.startswith("{")):
        sys.exit(f"{rstem}: the retry did not resume session {session}")
    fixed = read(response)
    if [r["axis_card_id"] for r in fixed["records"]] != [card]:
        sys.exit(f"{rstem}: expected one record for {card}; see {response.relative_to(ROOT)}")
    retries.mkdir(exist_ok=True)
    with (retries / f"{rstem}.json").open("x", encoding="utf-8") as f:
        f.write(response.read_text(encoding="utf-8").rstrip() + "\n")
    merged = run_cmd(WAVE_CHECK + ["merge", out.parent.name, str(n), str(k), f"--plan={PLAN.relative_to(ROOT)}"])
    if merged.returncode:
        sys.exit(f"merge failed:\n{merged.stdout}{merged.stderr}")
    rc, text, warned = check(n, save_as=rstem)
    print(text)
    after, reset_after = read_balance()
    meta.update(after=after, reset_after=reset_after.isoformat())
    save_meta(rstem, meta)
    print(f"{rstem}: balance {opening}% -> {after}%; wrote {(retries / (rstem + '.json')).relative_to(ROOT)}")
    if rc == 0:
        A = audit([n])
        print(audit_line(A))
        for p in A["problems"]:
            print("PROBLEM", p)
        if not warned and not A["problems"]:
            print(f"{stem} passes; write retries/{rstem}.notes.md, then `run {n + 1} <last>`")


def rebuild(last: int) -> dict:
    """Convert astra_fill_001..last again from raw JSON, each batch with its own model and effort, put the
    records in manifest order, compare them with the stored records, and validate the combined file."""
    try:
        from jsonschema import Draft202012Validator
        raw_schema = Draft202012Validator(read(DS / "schema" / "generation_output.schema.json"))
    except ImportError:
        raw_schema = None
    raw, stored, problems = [], [], []
    by_generator = collections.OrderedDict()  # (model, effort) -> raw records, in manifest order
    for n in range(1, last + 1):
        out = output_of(n)
        if out is None:
            problems.append(f"{name(n)}: no output on disk")
            continue
        gen = read(out)
        if raw_schema is not None and not raw_schema.is_valid(gen):
            problems.append(f"{name(n)}: raw output fails generation_output.schema.json")
        conv = [json.loads(line) for line in out.with_suffix(".jsonl").read_text(encoding="utf-8").splitlines()]
        if not batch_cards(n) == [r["axis_card_id"] for r in gen["records"]] == [r["provenance"]["axis_card_id"] for r in conv]:
            problems.append(f"{name(n)}: raw, stored and manifest order differ")
        raw += gen["records"]
        by_generator.setdefault(generator(n), []).extend(gen["records"])
        stored += conv
    if len({r["id"] for r in stored}) != len(stored) or len({r["axis_card_id"] for r in raw}) != len(raw):
        problems.append("duplicate record ids or cards")
    RUNS.mkdir(exist_ok=True)
    log, converted, conv_exit = "", {}, 0
    for (model, effort), records in by_generator.items():
        part_raw, part = run_file(f"rebuild_{model}.json"), run_file(f"rebuild_{model}.jsonl")
        part_raw.write_text(json.dumps({"records": records}, ensure_ascii=False), encoding="utf-8")
        conv = run_cmd(VIPII + ["convert", str(part_raw), str(PLAN / "cards.json"), str(part), "--stage=seed",
                                f"--model={model}", f"--effort={effort}", f"--packs={PLAN / 'packs.json'}",
                                f"--assignments={PLAN / 'assignments.json'}",
                                f"--prompt_versions={DS / 'seed' / 'prompt_versions.json'}"])
        log += conv.stdout + conv.stderr
        conv_exit = conv_exit or conv.returncode
        if part.exists():
            for line in part.read_text(encoding="utf-8").splitlines():
                converted[json.loads(line)["provenance"]["axis_card_id"]] = line
    combined = run_file("rebuild.jsonl")
    combined.write_text("".join(converted[r["axis_card_id"]] + "\n" for r in raw if r["axis_card_id"] in converted),
                        encoding="utf-8")
    val = run_cmd(VIPII + ["validate", str(combined), str(PLAN / "personas.json"), f"--packs={PLAN / 'packs.json'}"])
    log += val.stdout + val.stderr
    run_file(f"rebuild_{last:03d}.log").write_text(log, encoding="utf-8")
    same = [json.loads(l) for l in combined.read_text(encoding="utf-8").splitlines()] == stored
    if conv_exit or val.returncode:
        problems.append(f"convert exit {conv_exit}, validate exit {val.returncode}; see {run_file(f'rebuild_{last:03d}.log').relative_to(ROOT)}")
    if not same:
        problems.append("the rebuilt records differ from the stored .jsonl records")
    warnings = sorted({l.strip() for l in log.splitlines() if re.match(r"\s*W ", l)})
    summary = [l for l in log.splitlines() if re.match(r"(converted \d+|\d+/\d+ records pass)", l)]
    return {"records": len(stored), "same": same, "problems": problems, "warnings": warnings, "summary": summary}


def structured_pairs(numbers, units):
    """Disclosed structured values of this wave's records that another persona's record also discloses."""
    sys.path.insert(0, str(DS / "tools"))
    from vipii import STRUCTURED
    wave = {name(n) for n in numbers}
    keys = collections.defaultdict(dict)
    for u in units:
        rec = u["record"]
        if rec is None:
            continue
        pv = rec["provenance"]
        src = (pv["batch_id"], pv["axis_card_id"], u["split"], rec.get("persona_id") or rec["id"])
        for s in rec["spans"]:
            if s.get("normalized") and s["disclosed"] and s["label"] in STRUCTURED:
                keys[s["normalized"]][src] = s["label"]
    pairs = set()
    for value, matches in keys.items():
        for here, label in matches.items():
            if here[0] not in wave:
                continue
            for other in matches:
                if other[3] != here[3]:
                    pairs.add((label, value, *sorted([here, other])))
    return sorted(pairs)


def balance_table(first: int, last: int, folder: Path) -> list:
    rows = ["| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |",
            "|---|---:|---|---|---|"]
    hhmmss = lambda iso: datetime.fromisoformat(iso).strftime("%H:%M:%S")
    for n in range(first, last + 1):
        out = output_of(n)
        stems = [name(n)] + [f"{name(n)}_r{k}" for k in (1, 2) if meta_path(f"{name(n)}_r{k}").exists()]
        for stem in stems:
            m = load_meta(stem)
            if "after" not in m:
                rows.append(f"| {stem} | not closed | | | |")
                continue
            base = os.path.relpath(out.parent, folder)
            pre = "" if base == "." else base + "/"
            if stem == name(n):
                initial, latest = check_line(n, stem), check_line(n)
                if len(stems) > 1 and initial:
                    passed = f"{initial[0]}/{initial[1]} initially"
                else:
                    passed = f"{latest[0]}/{latest[1]}" if latest else "not checked"
                links = f"[{stem}]({pre}{stem}.json) · [JSONL]({pre}{stem}.jsonl) · [Notes]({pre}{stem}.notes.md)"
            else:
                k = len(read(out.parent / "retries" / f"{stem}.json")["records"])
                after = check_line(n, stem)
                passed = f"{k}/{k}" if after and after[2] == 0 else "failed again"
                notes = out.parent / "retries" / f"{stem}.notes.md"
                links = f"[{stem}]({pre}retries/{stem}.json)" + (f" · [Notes]({pre}retries/{stem}.notes.md)" if notes.exists() else "")
            rows.append(f"| {links} | {passed} | {m['before']}% → {m['after']}% | {hhmmss(m['reset_before'])} → "
                        f"{hhmmss(m['reset_after'])} | `{m['session']}` |")
    return rows


def cmd_close(first: int, last: int):
    numbers = list(range(first, last + 1))
    missing = [name(n) for n in numbers if output_of(n) is None]
    if missing:
        sys.exit(f"not generated yet: {', '.join(missing)}")
    groups = collections.OrderedDict()  # (folder, model) -> batch numbers
    for n in numbers:
        groups.setdefault((output_of(n).parent, generator(n)[0]), []).append(n)
    print("== wave_check")
    total_fail = 0
    for (folder, model), ns in groups.items():
        res = run_cmd(WAVE_CHECK + ["check", folder.name, str(ns[0]), str(ns[-1]), f"--plan={PLAN.relative_to(ROOT)}",
                                    f"--model={model}"])
        run_file(f"wave_{ns[0]:03d}_{ns[-1]:03d}.check.txt").write_text(res.stdout + res.stderr, encoding="utf-8")
        total_fail += res.returncode
        print(compact_check(res.stdout + res.stderr))
    print("\n== audit")
    A = audit(numbers)
    print(audit_line(A))
    for line in A["csv"]:
        print("  " + line)
    for p in A["problems"]:
        print("PROBLEM", p)
    print(f"\n== rebuild of {name(1)}-{name(last)} from raw JSON")
    R = rebuild(last)
    for line in R["summary"]:
        print(line)
    print(f"{R['records']} records; identical to the stored records: {R['same']}")
    for p in R["problems"]:
        print("PROBLEM", p)
    earlier = sorted(RUNS.glob(run_file("rebuild_warnings_").name + "[0-9]*.json"))
    earlier = [f for f in earlier if int(f.stem.rsplit("_", 1)[1]) < last]
    old = set(read(earlier[-1])) if earlier else None
    run_file(f"rebuild_warnings_{last:03d}.json").write_text(json.dumps(R["warnings"], ensure_ascii=False, indent=1), encoding="utf-8")
    if old is None:
        print(f"{len(R['warnings'])} conversion/validation warnings (no earlier rebuild to compare):")
        for w in R["warnings"]:
            print("  " + w)
    else:
        new = [w for w in R["warnings"] if w not in old]
        print(f"{len(R['warnings'])} conversion/validation warnings, {len(R['warnings']) - len(new)} unchanged since "
              f"{earlier[-1].stem.rsplit('_', 1)[1]}; new:" + ("" if new else " none"))
        for w in new:
            print("  " + w)
    sys.path.insert(0, str(DS / "tools"))
    from fill_plan import release_units
    units = release_units()
    on_disk = [u for u in units if u["record"] is not None]
    track = "ac-fill-" if SERIES == "astra_fill" else "ac-" + SERIES.removeprefix("astra_") + "-"
    fill = [u for u in units if u["card"]["axis_card_id"].startswith(track)]
    astra = collections.Counter(u["split"] for u in fill if u["record"] is not None and u["model"] in EFFORTS)
    print("\n== release on disk")
    print(f"{len(on_disk)} release records on disk; {track.strip('-').removeprefix('ac-')} "
          f"{sum(u['record'] is not None for u in fill)}/{len(fill)}; Astra by split {dict(astra)}")
    pairs = structured_pairs(numbers, units)
    print(f"structured values this wave shares with another persona: {len(pairs)}")
    for label, value, a, b in pairs:
        print(f"  {label} {value}: {a[1]} ({a[0]}, {a[2]}) / {b[1]} ({b[0]}, {b[2]})")
    print("\n== coverage projection (fill_plan.py topup, nothing written)")
    from fill_plan import topup_need, FLOOR, REGEX, SPLITS
    need = topup_need(units, 1.15)
    under = lambda key: [f"{sp} {l} {need['proj'][sp][l]:.1f}/{key(sp, l)}" for sp in SPLITS for l in REGEX
                         if need["proj"][sp][l] < key(sp, l)]
    print("projected under the floor:", ", ".join(under(lambda sp, l: FLOOR[sp][l])) or "none")
    print("projected under the 15% target:", ", ".join(under(lambda sp, l: need["goal"][sp][l])) or "none")
    cov = run_cmd([sys.executable, str(DS / "tools" / "fill_plan.py"), "topup"])
    run_file(f"topup_{last:03d}.txt").write_text(cov.stdout + cov.stderr, encoding="utf-8")
    for line in (cov.stdout + cov.stderr).splitlines():
        if re.match(r"(\s+(dev|test|test_ood)\s+\d+ slots ->|Total: )", line):
            print(line)
    report_folder = output_of(last).parent
    print(f"\n== balance table (links relative to {report_folder.name}/)")
    print("\n".join(balance_table(first, last, report_folder)))
    metas = [load_meta(name(n)) for n in numbers]
    drops = [m["before"] - m["after"] for m in metas if "after" in m]
    if drops:
        print(f"first launch at {metas[0]['before']}%, largest drop in one batch {max(drops)} points")
    if total_fail or A["problems"] or R["problems"]:
        sys.exit(2)


def main(argv):
    opts = dict(a[2:].partition("=")[::2] for a in argv[2:] if a.startswith("--"))
    args = [a for a in argv[2:] if not a.startswith("--")]
    cmd = argv[1] if len(argv) > 1 else ""
    use_track(opts.get("plan", "fill"))
    num = lambda s: int(s.removeprefix(SERIES + "_"))
    if cmd == "preflight" and len(args) == 2:
        return cmd_preflight(num(args[0]), num(args[1]))
    if cmd == "run" and len(args) == 2:
        return cmd_run(num(args[0]), num(args[1]), int(opts["allowance"]) if opts.get("allowance") else None)
    if cmd == "review" and args:
        return cmd_review([num(a) for a in args])
    if cmd == "notes" and len(args) >= 2:
        return cmd_notes(num(args[0]), args[1:], "force" in opts)
    if cmd == "retry" and len(args) == 3:
        return cmd_retry(num(args[0]), args[1], args[2])
    if cmd == "close" and len(args) == 2:
        return cmd_close(num(args[0]), num(args[1]))
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
