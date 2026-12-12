#!/usr/bin/env python3
"""Stage 1b: the fill plan that takes release v0.1 to 2,000 records (GENERATION_GUIDELINE.md §2, §7, §9).

    python3 dataset/tools/fill_plan.py partition
    python3 dataset/tools/fill_plan.py plan dataset/fill
    python3 dataset/tools/fill_plan.py topup [--margin=1.15] [--write]
    python3 dataset/tools/fill_plan.py topup2 [--write | --replan]

partition  Splits the generated records and the kept Seed A and B cards by scenario, then prints, per
           regex label, secret kind and side, what those records hold, what the floors still need, and
           how much room the scenarios have left. Writes nothing.
plan OUT   Writes the fill plan to OUT, which must not exist yet: partition.json, cards.json,
           packs.json, personas.json, assignments.json, batches/ and coverage_report.md.
topup      Sizes the Fable top-up for the regex labels the release will still lack: the records on disk
           plus the cards not yet generated (estimated at their model's yield), against the floors times
           the margin; then an estimate of the Fable cards per split, packed on scenarios with room.
           Writes nothing, and counts a written top-up plan as pending cards; run it again as the Astra
           waves land. With --write, samples the cards with the fill sampler (Fable only, PII cards,
           short or medium), adds TECH_CARDS PII-free cards in technical formats with machine-made
           look-alikes, and writes the plan to dataset/topup/, which must not exist yet.
topup2     The second top-up, for GPT-6.3 Astra (decided 2026-12-12): look-alikes shaped like a health
           insurance number, a tax code and a licence plate (LOOKALIKE_SHAPES), the thinnest in test, up to
           LOOKALIKE_GOAL per split, three to a PII-free card; and ctx_kw: none PII cards for the labels of
           CTX_FREE until their keyword-free share in test reaches 25% (§12). Counts the finished release
           and prints what each split needs; with --write, writes the plan to dataset/topup2/, which must
           not exist yet. Its batches are astra_topup2_NNN, run with `astra_wave.py ... --plan=topup2`.
           --replan keeps the batches whose records are all on disk, drops the cards not yet generated,
           plans their need again and writes the plan back with the kept batches first (the old plan is
           moved to dataset/topup2.old for comparison).

Release v0.1 is fixed at Fable 800, Neon 800, Astra 400 records, split dev 900 / test 800 /
test_ood 300 (CELLS). The split is by scenario only: a record that uses a held-out axis value is
test_ood; every scenario such a record uses is held, and so are its other records (test); the other
scenarios in use are dealt whole to dev or to the held side; unused scenarios are held. New scenarios
(assets/scenarios_fill.json) carry their side.

The frozen seed plan, the frozen Astra plan and the frozen scenario bank are read, never written.
Standard library only. The output is the same under any PYTHONHASHSEED.
"""
import collections
import json
import math
import random
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import assets  # noqa: E402
import astra_plan  # noqa: E402
import vipii as V  # noqa: E402

DS = Path(__file__).resolve().parents[1]
WS = DS.parent
SEED = DS / "seed"

MODELS = {"fable": "claude-fable-5-2", "gemini": "gemini-4-neon", "astra": "gpt-6.2-astra"}
GENERATED = {"fable": (1, 80), "gemini": (1, 104), "astra": (1, 12)}  # batches with outputs, kept as they are
KEPT = {"fable": (81, 128), "gemini": (105, 126)}  # planned Seed A and B batches still to send, unchanged
# Kept batches written by another model than planned: Seed B Wave 11 by Fable, because Neon's quota ran out
# (decided 2026-12-08). The fill plan (units, partition.json, CELLS) still counts them as Neon, so it stays as
# it was written; release_units counts them under the model that writes them.
MOVED = {f"gemini_{n:03d}": "fable" for n in range(116, 127)}
# Fill batches that a later model of the same family writes (switched 2026-12-12): GPT-6.3 Astra, at effort high,
# from astra_fill_086. assignments.json names it on their cards. Until it has fill records, the coverage projection
# estimates its cards at the yields of the model it replaced.
SWITCHED = {"astra_fill": (86, "gpt-6.3-astra"), "astra_topup2": (1, "gpt-6.3-astra")}
REPLACES = {"gpt-6.3-astra": "gpt-6.2-astra"}


def model_id(prefix: str, batch: str) -> str:
    """The model that writes a planned batch: its family's model in MODELS, or the switch in SWITCHED."""
    series, _, number = batch.rpartition("_")
    first, model = SWITCHED.get(series, (None, None))
    return model if first is not None and int(number) >= first else MODELS[prefix]
SPLITS = ("dev", "test", "test_ood")
CELLS = {"fable": {"dev": 360, "test": 320, "test_ood": 120},
         "gemini": {"dev": 360, "test": 320, "test_ood": 120},
         "astra": {"dev": 180, "test": 160, "test_ood": 60}}
DEV_EXISTING = 600  # generated and kept records dealt to dev; the new dev cards make up the rest of 900

TIER_A = ["NATIONAL_ID", "PHONE", "EMAIL", "CARD_NUMBER", "IP_ADDRESS"]
TIER_B = ["BANK_ACCOUNT", "DATE_OF_BIRTH", "PASSPORT", "DRIVER_LICENSE", "LICENSE_PLATE", "TAX_CODE",
          "SOCIAL_INSURANCE", "HEALTH_INSURANCE", "OLD_NATIONAL_ID"]
REGEX = TIER_A + TIER_B
SECRET_KINDS = ["otp", "pin", "cvv", "card_expiry", "password", "api_key"]
MARGIN = 1.15  # plan above the floors of GENERATION_GUIDELINE.md §12
FLOOR = {"test": {**{l: 100 for l in TIER_A}, **{l: 80 for l in TIER_B}},
         "dev": {l: 60 for l in REGEX}, "test_ood": {l: 20 for l in REGEX}}
SECRET_FLOOR = {"dev": 25, "test": 25, "test_ood": 0}
MAX_USES = 8  # cards per scenario, generated and kept ones included
MIN_SCENARIOS = 6  # scenarios per rare label per side


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def target(split, label):
    return math.ceil(FLOOR[split][label] * MARGIN)


def secret_target(split):
    return math.ceil(SECRET_FLOOR[split] * MARGIN)


def plan_of(prefix):
    return SEED / "astra" if prefix == "astra" else SEED


def batch_no(batch):
    return int(batch.rsplit("_", 1)[1])


def span_labels(s):
    """The labels a disclosed person-owned span counts for: its label and its alt labels."""
    if not s["disclosed"] or s.get("owner") == "org":
        return []
    return [s["label"]] + list(s.get("alt_labels", []))


# ---------------------------------------------------------------- scenarios
def load_fill_scenarios():
    """New scenarios, each bound to a side, and an overlay that adds secret kinds and labels to scenarios
    of the frozen bank. Missing until assets/scenarios_fill.json is written."""
    path = DS / "assets" / "scenarios_fill.json"
    if not path.exists():
        return [], {}
    d = read(path)
    return d["scenarios"], d.get("overlay", {})


def all_scenarios(topup=False):
    """Every scenario by id, with the overlay applied and `secrets` set (empty when none). `base_labels`
    keeps the labels a scenario had before the overlay. The scenarios added for the top-up only with topup."""
    fill, overlay = load_fill_scenarios()
    out = {}
    for s in assets.load_scenarios() + [s for s in fill if topup or not s.get("topup")]:
        s = dict(s, labels=list(s["labels"]), base_labels=list(s["labels"]), secrets=list(s.get("secrets", [])))
        extra = overlay.get(s["id"], {})
        s["labels"] += [l for l in extra.get("labels", []) if l not in s["labels"]]
        s["secrets"] += [k for k in extra.get("secrets", []) if k not in s["secrets"]]
        out[s["id"]] = s
    return out


def carries(sc, label, base=False):
    """True if a card on this scenario can require the label: the scenario lists it (before the overlay
    when base), or one of its formats carries it by nature (an IP address in a log)."""
    return label in sc["base_labels" if base else "labels"] or any(label in assets.CFG["fmt_labels"].get(f, []) for f in sc["fmts"])


# ---------------------------------------------------------------- what exists
def units():
    """One unit per generated record and per kept card: model, card, scenario id, persona id, split rule
    inputs, and the record (None for a kept card). Fails if an output is missing, doubled or retired."""
    out = []
    for prefix, (lo, hi) in GENERATED.items():
        plan = plan_of(prefix)
        cards = {c["axis_card_id"]: c for c in read(plan / "cards.json")}
        assign = {a["axis_card_id"]: a for a in read(plan / "assignments.json")}
        files = collections.defaultdict(list)
        for f in sorted(WS.glob(f"{prefix.capitalize()}2026*/{prefix}_[0-9][0-9][0-9].jsonl")):
            files[f.stem].append(f)
        want = {f"{prefix}_{n:03d}" for n in range(lo, hi + 1)}
        bad = sorted(set(files) - want) + sorted(b for b in want if len(files.get(b, [])) != 1)
        if bad:
            sys.exit(f"{prefix}: outputs missing, doubled or outside the kept range: {bad[:10]}")
        for batch in sorted(want):
            for line in files[batch][0].read_text(encoding="utf-8").splitlines():
                rec = json.loads(line)
                cid = rec["provenance"]["axis_card_id"]
                out.append({"model": prefix, "card": cards[cid], "sc": assign[cid]["scenario_id"],
                            "persona": assign[cid]["persona_id"], "batch": batch, "record": rec})
        if prefix in KEPT:
            klo, khi = KEPT[prefix]
            for a in read(plan / "assignments.json"):
                if a["batch"].rsplit("_", 1)[0] == prefix and klo <= batch_no(a["batch"]) <= khi:
                    out.append({"model": prefix, "card": cards[a["axis_card_id"]], "sc": a["scenario_id"],
                                "persona": a["persona_id"], "batch": a["batch"], "record": None})
    for u in out:
        u["ood"] = assets.uses_holdout(u["card"])
    return out


def spans_per_card(us):
    """Per regex label: the mean number of its disclosed person-owned spans in a record whose card
    requires it. Used to turn span needs into cards, and to estimate what kept cards will add."""
    tot, n = collections.Counter(), collections.Counter()
    for u in us:
        if u["record"] is None:
            continue
        c = collections.Counter(l for s in u["record"]["spans"] for l in span_labels(s))
        for l in u["card"]["labels_required"]:
            if l in REGEX:
                tot[l] += c[l]
                n[l] += 1
    return {l: (tot[l] / n[l] if n[l] else 1.5) for l in REGEX}


def contribution(u, spc):
    """Spans per regex label and secrets per kind that a unit gives: counted on a record, estimated on a
    kept card (spans per card for each regex label it requires; one otp where it lists one)."""
    if u["record"] is not None:
        lab = collections.Counter(l for s in u["record"]["spans"] for l in span_labels(s) if l in REGEX)
        sec = collections.Counter(x["kind"] for x in u["record"].get("secrets", []))
        return lab, sec
    lab = collections.Counter({l: spc[l] for l in u["card"]["labels_required"] if l in REGEX})
    sec = collections.Counter(k for k in u["card"]["negatives_required"] if k == "otp")
    return lab, sec


# ---------------------------------------------------------------- partition
class Partition:
    """Scenario sides and record splits for the generated and kept records, and what each split holds."""

    def __init__(self, us, scen):
        self.us, self.scen = us, scen
        self.spc = spans_per_card(us)
        self.contrib = [contribution(u, self.spc) for u in us]
        self.by_sc = collections.defaultdict(list)
        for i, u in enumerate(us):
            self.by_sc[u["sc"]].append(i)
        self.held_bound = sorted({u["sc"] for u in us if u["ood"]})
        self.free = sorted(set(self.by_sc) - set(self.held_bound))
        self.unused = sorted(s for s in scen if s not in self.by_sc and not scen[s].get("side"))
        self.new = sorted(s for s in scen if scen[s].get("side"))
        self.side = self.deal()

    def split_of(self, side, u):
        return "test_ood" if u["ood"] else ("dev" if side.get(u["sc"]) == "dev" else "test")

    def tally(self, side):
        """Records per model and split, spans per split and label, secrets per split and kind."""
        rec = collections.Counter()
        lab = {sp: collections.Counter() for sp in SPLITS}
        sec = {sp: collections.Counter() for sp in SPLITS}
        for u, (l, s) in zip(self.us, self.contrib):
            sp = self.split_of(side, u)
            rec[(u["model"], sp)] += 1
            lab[sp].update(l)
            sec[sp].update(s)
        return rec, lab, sec

    def uses(self):
        return collections.Counter(u["sc"] for u in self.us)

    def need_cards(self, lab):
        """New cards each rare label needs per split, from its span shortfall and its spans per card."""
        return {sp: {l: math.ceil(max(0.0, target(sp, l) - lab[sp][l]) / self.spc[l]) for l in REGEX} for sp in SPLITS}

    def room(self, side, label, which, new=True):
        """Cards a side's scenarios can still take for a label. which: dev, test (held, no held-out
        domain) or test_ood (held, any domain). new=False leaves out the new scenarios and the overlay
        labels, so that the deal does not move when scenarios_fill.json changes. Returns (room, scenarios
        with room)."""
        hold_dom = set(assets.CFG["holdouts"]["domain"])
        use, total, n = self.uses(), 0, 0
        for sid, sc in self.scen.items():
            if not new and sc.get("side"):
                continue
            s_side = sc.get("side") or side.get(sid, "held")
            if (which == "dev") != (s_side == "dev") or sc["pii_free"] or not carries(sc, label, base=not new):
                continue
            if which == "dev" and sc["domain"] in hold_dom:
                continue
            if which == "test" and sc["domain"] in hold_dom:
                continue
            left = max(0, MAX_USES - use[sid])
            total += left
            n += left > 0
        return total, n

    def score(self, side):
        rec, lab, _ = self.tally(side)
        over = sum(max(0, rec[(m, sp)] - CELLS[m][sp]) for m in CELLS for sp in SPLITS)
        need = self.need_cards(lab)
        short = 0
        for l in REGEX:
            for which in ("dev", "test"):
                r, n = self.room(side, l, which, new=False)
                short += max(0, need[which][l] - r) + 3 * max(0, MIN_SCENARIOS - n)
        return (over, short, sum(need[sp][l] for sp in SPLITS for l in REGEX))

    def deal(self):
        """Deal the free scenarios whole: in a shuffled order, to dev while dev stays within
        DEV_EXISTING records, the rest to the held side. Keep the best of 200 shuffles."""
        best = None
        for trial in range(200):
            rng = random.Random(f"fill-deal-{trial}")
            order = list(self.free)
            rng.shuffle(order)
            side, n = {}, 0
            for sid in order:
                k = len(self.by_sc[sid])
                side[sid] = "dev" if n + k <= DEV_EXISTING else "held"
                n += k if side[sid] == "dev" else 0
            for sid in self.held_bound + self.unused:
                side[sid] = "held"
            key = self.score(side)
            if best is None or key < best[0]:
                best = (key, trial, side)
        self.trial = best[1]
        return best[2]

    def report(self):
        side = self.side
        rec, lab, sec = self.tally(side)
        need = self.need_cards(lab)
        out = [f"Units: {len(self.us)} ({sum(u['record'] is not None for u in self.us)} records, "
               f"{sum(u['record'] is None for u in self.us)} kept cards). Best deal: trial {self.trial}.",
               f"Scenarios: {len(self.held_bound)} bound to the held side by OOD records, {len(self.free)} dealt "
               f"({sum(side[s] == 'dev' for s in self.free)} dev, {sum(side[s] == 'held' for s in self.free)} held), "
               f"{len(self.unused)} unused (held), {len(self.new)} new.",
               f"Held-bound records outside OOD: {sum(1 for u in self.us if not u['ood'] and u['sc'] in set(self.held_bound))}.",
               "", "Records per model and split (existing + kept -> cell, new cards):"]
        for m in CELLS:
            out.append(f"  {m:7s} " + "  ".join(f"{sp} {rec[(m, sp)]} -> {CELLS[m][sp]} [{CELLS[m][sp] - rec[(m, sp)]}]" for sp in SPLITS))
        out.append("  total   " + "  ".join(f"{sp} {sum(rec[(m, sp)] for m in CELLS)} -> {sum(CELLS[m][sp] for m in CELLS)}" for sp in SPLITS))
        out += ["", "Regex labels: spans per card; per split: spans held / target, new cards needed; room as cards (scenarios)."]
        for l in REGEX:
            rd, nd = self.room(side, l, "dev")
            rt, nt = self.room(side, l, "test")
            ro, no = self.room(side, l, "test_ood")
            out.append(f"  {l:17s} spc {self.spc[l]:.2f} | dev {lab['dev'][l]:5.0f}/{target('dev', l)} need {need['dev'][l]:3d} room {rd:4d} ({nd:2d})"
                       f" | test {lab['test'][l]:5.0f}/{target('test', l)} need {need['test'][l]:3d} room {rt:4d} ({nt:2d})"
                       f" | ood {lab['test_ood'][l]:4.0f}/{target('test_ood', l)} need {need['test_ood'][l]:3d} room {ro:4d} ({no:2d})")
        out += ["", "Secrets: per split held / target."]
        for k in SECRET_KINDS:
            out.append(f"  {k:12s} " + "  ".join(f"{sp} {sec[sp][k]}/{secret_target(sp)}" for sp in SPLITS))
        return "\n".join(out)

    def to_json(self):
        side = self.side
        return {"_note": "Release v0.1 split by scenario (GENERATION_GUIDELINE.md §9). `scenarios` gives every "
                         "scenario's side: dev, or held (test and test_ood). `records` gives the split of every "
                         "generated record and kept card by axis_card_id and model.",
                "scenarios": {sid: (self.scen[sid].get("side") or side.get(sid, "held")) for sid in sorted(self.scen)},
                "records": [{"axis_card_id": u["card"]["axis_card_id"], "model": MODELS[u["model"]], "batch": u["batch"],
                             "scenario_id": u["sc"], "split": self.split_of(side, u),
                             "status": "generated" if u["record"] is not None else "kept"} for u in self.us]}


# ---------------------------------------------------------------- plan: settings
RARE = ["CARD_NUMBER", "IP_ADDRESS", "PASSPORT", "DRIVER_LICENSE", "LICENSE_PLATE", "TAX_CODE", "SOCIAL_INSURANCE",
        "HEALTH_INSURANCE", "OLD_NATIONAL_ID"]  # the regex labels the floors upsample
FORM_EXTRA = {"partial": 18, "masked": 12, "obfuscated": 8, "split": 25}  # replaces CFG["form_extra"] for the fill.
# Split applies only to a card in a split format (log, table_csv, form, json, ocr) with a numeric label, about a
# quarter of the multi-label PII cards: 25 there is about 7% of them.
PII_FREE = 0.25
LENGTHS = {"fable": {"short": 45, "medium": 43, "long": 12}, "gemini": {"short": 45, "medium": 43, "long": 12},
           "astra": {"short": 53, "medium": 47}}  # long inputs come from the kept Seed A and B cards
RARE_CAP = {"short": 2, "medium": 2, "long": 3, "xlong": 3}
DENSITY = {"zero": 25, "single": 12, "medium": 36, "dense": 15, "overlapping": 12}  # fewer single-label cards than
# the seed marginals (zero 25, single 20): a single card holds one rare label, and the earlier records have plenty
CTX_NONE = {"dev": 0.30, "test": 0.35, "test_ood": 0.30}  # share of cards with a Tier B label
CONFUSABLE_SHARE = 0.40  # PII cards with one confusable; every PII-free card has two
SHAPES = {"NATIONAL_ID": 25, "PHONE": 20, "CARD_NUMBER": 15, "DATE_OF_BIRTH": 15, "OLD_NATIONAL_ID": 10,
          "PASSPORT": 8, "LICENSE_PLATE": 7}
SHAPE_KIND = {"NATIONAL_ID": "ref_id", "PHONE": "ref_id", "CARD_NUMBER": "ref_id", "OLD_NATIONAL_ID": "ref_id",
              "PASSPORT": "product_code", "LICENSE_PLATE": "product_code", "DATE_OF_BIRTH": "non_dob_date",
              "HEALTH_INSURANCE": "product_code", "TAX_CODE": "ref_id"}  # the last two: the second top-up only
ID_LABELS = ("NATIONAL_ID", "OLD_NATIONAL_ID", "PASSPORT", "DRIVER_LICENSE")
KEY_PREFIXES = ["vtk_live_", "qhx_", "nvk-", "tmx_prod_", "dpk_", "zlx_", "sgw_"]  # invented; none is a provider's
CAPACITY = {"fable": 8, "gemini": 8, "astra": 3}
HOLD_ITEMS = [("fmt", v) for v in assets.CFG["holdouts"]["fmt"]] + \
             [("domain", v) for v in assets.CFG["holdouts"]["domain"]] + [("_form", v) for v in assets.CFG["holdouts"]["form"]]
ID_TAG = {"dev": "dev", "test": "test", "test_ood": "testood"}
ATTEMPTS = 12  # seeds tried per split; the first whose cards meet every target is kept


# ---------------------------------------------------------------- plan: cards
class Need:
    """What one split still needs from its new cards: cards per regex label, secrets per kind, cards and
    PII cards left, and the ctx_kw tally. The split's samplers, one per model, share it."""

    def __init__(self, split, rem, sec_rem, cards, pii):
        self.split, self.rem, self.sec_rem = split, rem, sec_rem
        self.cards_left, self.pii_left = cards, pii
        self.tier_b = self.ctx_none = 0


class FillSampler(assets.Sampler):
    """The seed sampler with the fill's scenarios, lengths, label weights and scenario cap."""

    def __init__(self, rng, scs, split, total, model, nd, sc_use):
        super().__init__(rng, [], split, total)
        self.scs, self.model, self.nd, self.sc_use = scs, model, nd, sc_use
        self.lengths = LENGTHS[model]
        self.pii, self.fmt_allow, self.must_secret = True, None, None

    def _values(self, axis, ood_free):
        vals = super()._values(axis, ood_free)
        if axis == "length":
            vals = [v for v in vals if v in self.lengths]
        elif axis == "density" and self.pii:
            vals = [v for v in vals if v != "zero"]
        elif axis == "fmt" and self.fmt_allow is not None:
            vals = [v for v in vals if v in self.fmt_allow]
        return vals

    def _pick(self, axis, allowed):
        if axis not in ("length", "density"):
            return super()._pick(axis, allowed)
        m = self.lengths if axis == "length" else DENSITY
        tot = sum(m.values())
        w = [max(0.08 * m[v] / tot, m[v] / tot * (self.done + 1) - self.count[axis][v]) for v in allowed]
        return self.rng.choices(allowed, weights=w)[0]

    def need(self, label):
        """Rare labels by what the split still needs of them; the other regex labels get a lift while
        under target; the rest follow the quota as in the seed plan."""
        rem = self.nd.rem.get(label, 0)
        if label in RARE:
            return 2.0 + 6.0 * rem / max(1, self.nd.pii_left) if rem > 0 else 0.05
        return super().need(label) + (1.0 if rem > 0 else 0.0)

    def _scenario(self, card, want_collision, must_label=None):
        """As in the seed sampler, with three changes: no least-used rule (a scenario takes at most MAX_USES
        cards, earlier ones included, and one with more room left is likelier); a scenario in the card's
        format but another domain is a candidate from the start, at half weight, so that a card can reach the
        scenarios that hold two rare labels; and those scenarios are much likelier."""
        zero, fmt = card["density"] == "zero", card["fmt"]
        pool = [s for s in self.scs if s["pii_free"] == zero and self.sc_use[s["id"]] < MAX_USES
                and (not must_label or label_ok(s, must_label, fmt))
                and (not self.must_secret or self.must_secret in s["secrets"])]
        if card.get("code_switch") == "english_carrier":
            pool = [s for s in pool if assets.collision_neg_kind(s) != "name_as_word"]
        tiers = [[s for s in pool if fmt in s["fmts"] and (s["domain"] == card["domain"] or (
                     s["domain"] not in self.hold["domain"] and not card.get("_fixed_domain")))],
                 [s for s in pool if s["domain"] == card["domain"]]]
        for i, cand in enumerate(tiers):
            if card.get("num_fmt") == "mixed" and not zero:
                cand = [s for s in cand if sum(l in assets.FORMATTABLE for l in s["labels"]) >= 2] or cand
            if not cand:
                continue
            self.fmt_fallback += i == 1

            def weight(s):  # room left, labels behind, and the number of other rare labels still needed
                room = (MAX_USES - self.sc_use[s["id"]]) / MAX_USES * (1 if s["domain"] == card["domain"] else 0.5)
                if zero:
                    return room
                ns = [self.need(l) for l in s["labels"]]
                more = sum(1 for l in RARE if l != must_label and self.nd.rem.get(l, 0) > 0 and label_ok(s, l, fmt))
                # a single-label card holds one rare label: it leaves the scenarios that hold two to other cards
                lift = 1 / (1 + more) if card["density"] == "single" else (1 + more) ** 2
                return (0.2 + max(ns) + sum(ns) / len(ns)) * room * lift
            return self.rng.choices(cand, weights=[weight(s) for s in cand])[0]
        return None


def label_ok(s, label, fmt=None):
    """True if a card on scenario s, in format fmt (any format it lists when None), can require label."""
    if label in s["labels"]:
        return True
    return any(label in assets.CFG["fmt_labels"].get(f, []) for f in ([fmt] if fmt else s["fmts"]))


def fmts_for(s, label, hold):
    """The formats a card on scenario s can take to require label (None: any) under the held-out item."""
    fl = assets.CFG["fmt_labels"]
    out = s["fmts"] if not label or label in s["labels"] else [f for f in s["fmts"] if label in fl.get(f, [])]
    return [f for f in out if f == hold[1]] if hold and hold[0] == "fmt" else out


def candidates(S, zero, secret=None, label=None, hold=None):
    return [s for s in S.scs if s["pii_free"] == zero and S.sc_use[s["id"]] < MAX_USES
            and (not secret or secret in s["secrets"]) and (not hold or hold[0] != "domain" or s["domain"] == hold[1])
            and fmts_for(s, label, hold)]


def consistent(c):
    """The constraints the seed sampler set up on labels, checked again after the rare-label cap."""
    labels = c["labels_required"]
    numeric = [l for l in labels if l in assets.NUMERIC]
    if c["num_fmt"] == "mixed" and sum(l in assets.FORMATTABLE for l in labels) < 2:
        return False
    if c["num_fmt"] not in ("plain", "mixed") and not any(l in assets.FORMATTABLE for l in labels):
        return False
    if c["num_fmt"] == "intl" and "PHONE" not in labels:
        return False
    for f in c["form_targets"]:
        if f in ("partial", "split") and not numeric:
            return False
        if f in ("masked", "obfuscated") and not (numeric or {"PERSON", "EMAIL"} & set(labels)):
            return False
    if c["density"] == "overlapping" and not (sum(l in V.STRUCTURED for l in labels) >= 2
                                               or ("PERSON" in labels and {"EMAIL", "USERNAME"} & set(labels))):
        return False
    return True


def top_up(c, sc, nd, label, rng):
    """Add rare labels the scenario carries and the split still needs, up to the cap: appended while the
    density allows another label, otherwise in place of a label the split does not need."""
    if c["density"] in ("zero", "single"):
        return
    labels = c["labels_required"]
    hi = assets.CFG["labels_by_density"][c["density"]][1]
    if c["length"] == "short":
        hi = min(hi, 2 if c["fmt"] in assets.TIGHT else 3)
    keep = {labels[0], label, "ADDRESS"} | ({"PERSON"} if c["casing"] == "upper" or sc.get("collision") else set()) | \
        ({"PHONE"} if c["num_fmt"] == "intl" else set())
    while sum(l in RARE for l in labels) < RARE_CAP[c["length"]]:
        opts = [l for l in RARE if l not in labels and nd.rem[l] > 0 and label_ok(sc, l, c["fmt"])]
        if not opts:
            return
        add = rng.choices(opts, weights=[nd.rem[l] for l in opts])[0]
        if len(labels) < hi:
            labels.append(add)
            continue
        out = [l for l in reversed(labels) if l not in RARE and l not in keep and nd.rem.get(l, 0) <= 0]
        if not out:
            return
        i = labels.index(out[0])
        labels[i] = add
        if not consistent(c):
            labels[i] = out[0]
            return


def finish(S, nd, rng, c, sc, secret, label, seen_specs, shape_pool=None, n_shapes=None):
    """Fill-only parts of a card: the rare-label cap, secrets, ctx_kw none and confusables (n_shapes of
    shape_pool when given). False if the card has to be sampled again."""
    labels = c["labels_required"]
    if label and label not in labels:
        return False
    rare = [l for l in labels if l in RARE]
    while len(rare) > RARE_CAP[c["length"]]:  # drop what the split needs least, never the card's own label
        drop = [l for l in rare if l not in (label, sc["labels"][0])] or [l for l in rare if l != label]
        if not drop:
            return False
        out = min(reversed(drop), key=lambda l: nd.rem.get(l, 0))
        labels.remove(out)
        rare.remove(out)
    if c["density"] != "zero" and not consistent(c):
        return False
    top_up(c, sc, nd, label, rng)
    secrets = []
    if "otp" in c["negatives_required"]:  # an OTP is a secret, not a look-alike, from prompt v3 on
        c["negatives_required"].remove("otp")
        secrets.append("otp")
    for k in sc["secrets"]:
        if k not in secrets and (k == secret or (nd.split != "test_ood" and nd.sec_rem[k] > 0) or rng.random() < 0.5):
            secrets.append(k)
    secrets = [k for k in SECRET_KINDS if k in secrets]
    if any(l in TIER_B for l in labels) and c["ctx_kw"] != "none" and nd.ctx_none < CTX_NONE[nd.split] * (nd.tier_b + 1):
        c["ctx_kw"] = "none"
    shapes = []
    n = n_shapes if n_shapes is not None else 2 if c["density"] == "zero" else int(rng.random() < CONFUSABLE_SHARE)
    pool = dict(shape_pool or SHAPES)
    for _ in range(n):
        keys = list(pool)
        pick = rng.choices(keys, weights=[pool[k] * (3 if k in labels else 1) for k in keys])[0]
        shapes.append(pick)
        del pool[pick]
    out = {}
    for k, v in c.items():
        if k == "scenario":
            if secrets:
                out["secrets_required"] = secrets
            if shapes:
                out["confusables_required"] = shapes
        out[k] = v
    c.clear()
    c.update(out)
    spec = astra_plan.card_spec(c)
    if spec in seen_specs:
        return False
    seen_specs.add(spec)
    return True


def gen_card(S, nd, rng, zero, hold_count, seen_specs, notes):
    """One card: a secret kind and a rare label it must carry, chosen by what the split still needs and
    what the scenarios with room allow, and on test_ood the held-out value; then sampled. A card that
    cannot be completed gives up the secret, then the label."""
    split, secret, label, hold = nd.split, None, None, None
    if split != "test_ood":
        want = sum(max(0, v) for v in nd.sec_rem.values())  # PII-free cards take secrets first, sparing PII cards
        if want and rng.random() < (0.5 if zero else min(1.0, want / (1.3 * nd.cards_left))):
            kinds = [k for k in SECRET_KINDS if nd.sec_rem[k] > 0 and candidates(S, zero, secret=k)]
            if kinds:
                secret = rng.choices(kinds, weights=[nd.sec_rem[k] for k in kinds])[0]
    items = [None]
    if split == "test_ood":
        items = [h for h in HOLD_ITEMS if not zero or h[0] != "_form"]
    if not zero:  # dev and test need more rare-label slots than they have PII cards: every PII card takes one
        want = sum(max(0, nd.rem[l]) for l in RARE)
        if want and (split != "test_ood" or rng.random() < min(1.0, want / max(1, nd.pii_left))):
            ok = [l for l in RARE if nd.rem[l] > 0 and any(candidates(S, zero, secret, l, h) for h in items)]
            if ok:
                label = rng.choices(ok, weights=[nd.rem[l] for l in ok])[0]
    if split == "test_ood":
        fit = [h for h in items if candidates(S, zero, secret, label, h)] or items
        hold = min(fit, key=lambda h: (hold_count[h], HOLD_ITEMS.index(h)))
    tried = []
    for sec, lab in ((secret, label), (secret, None), (None, label), (None, None)):
        if (sec, lab) in tried:
            continue
        tried.append((sec, lab))
        cands = candidates(S, zero, sec, lab, hold)
        if not cands:
            continue
        S.pii, S.must_secret = not zero, sec
        S.fmt_allow = {f for s in cands for f in fmts_for(s, lab, hold)} if (sec or lab or hold) else None
        fixed = {"density": "zero"} if zero else {}
        if lab:
            fixed["_label"] = lab
        if hold:
            fixed[hold[0]] = hold[1]
            if hold[0] == "_form":
                fixed["density"] = rng.choice(["medium", "dense", "overlapping"])
        for _ in range(60):
            got = S.card(fixed)
            if got and finish(S, nd, rng, got[0], got[1], sec, lab, seen_specs):
                if (sec, lab) != (secret, label):
                    notes.append(f"{split}: a card gave up {'secret ' + secret if secret != sec else ''}"
                                 f"{' and ' if secret != sec and label != lab else ''}{'label ' + label if label != lab else ''}")
                return got[0], got[1], hold
    sys.exit(f"{split}: no card could be sampled for {S.model} (secret {secret}, label {label}, hold {hold})")


def commit(S, nd, c, sc, hold, hold_count):
    S.commit(c, sc)
    nd.cards_left -= 1
    nd.pii_left -= c["density"] != "zero"
    for l in c["labels_required"]:
        if l in nd.rem:
            nd.rem[l] -= 1
    for k in c.get("secrets_required", []):
        nd.sec_rem[k] -= 1
    if any(l in TIER_B for l in c["labels_required"]):
        nd.tier_b += 1
        nd.ctx_none += c["ctx_kw"] == "none"
    if hold:
        hold_count[hold] += 1


def sample_split(split, cells, nd, scs, sc_use, seen_specs, notes, attempt=0, pii_free=PII_FREE, lengths=None, seed="fill"):
    """The split's new cards, the models interleaved so that each gets its share of the rare labels."""
    tag = f"-{attempt}" if attempt else ""
    samplers = {m: FillSampler(random.Random(f"{seed}-{m}-{split}{tag}"), scs, split, cells[m], m, nd, sc_use) for m in cells}
    for S in samplers.values():
        S.lengths = lengths or S.lengths
    zeros = {m: round(pii_free * cells[m]) for m in cells}
    done, zdone, hold_count, out = collections.Counter(), collections.Counter(), collections.Counter(), []
    order = list(cells)
    while sum(done.values()) < sum(cells.values()):
        m = max((m for m in order if done[m] < cells[m]), key=lambda m: ((cells[m] - done[m]) / cells[m], -order.index(m)))
        S = samplers[m]
        zero = S.rng.random() < (zeros[m] - zdone[m]) / (cells[m] - done[m])
        c, sc, hold = gen_card(S, nd, S.rng, zero, hold_count, seen_specs, notes)
        commit(S, nd, c, sc, hold, hold_count)
        out.append((c, sc, m))
        done[m] += 1
        zdone[m] += zero
    return out, samplers


# ---------------------------------------------------------------- plan: packs
def weak_digits(d):
    return len(set(d)) <= 2 or d in "01234567890" or d in "9876543210" or V.placeholder_like(d)


def gen_secret(kind, text, rng):
    t = text.lower()
    if kind == "otp":
        n = 8 if rng.random() < 0.1 else 6
        return assets.clean(lambda: assets.rdigits(rng, n))
    if kind in ("pin", "cvv"):
        n = 3 if kind == "cvv" else 6 if re.search(r"6 số|smart otp|định danh|passcode|ví điện tử", t) else \
            4 if re.search(r"atm|thẻ|khóa cửa|máy in|chấm công", t) else rng.choice([4, 6])
        while True:
            v = assets.rdigits(rng, n)
            if not weak_digits(v):
                return v
    if kind == "card_expiry":
        return f"{rng.randint(1, 12):02d}/{rng.randint(27, 31)}"
    if kind == "password":
        if "wifi" in t:
            stem = rng.choice(["camon", "xinchao", "khachquy", "chaoban", "wifi", "free", "caphe", "thanks"])
            return stem + rng.choice(["", "@", "_", "."]) + assets.clean(lambda: assets.rdigits(rng, rng.choice([3, 4, 6])))
        if re.search(r"tạm|lần đầu|cơ sở dữ liệu|cấu hình|dịch vụ|tệp", t):
            pool = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789"
            while True:
                v = "".join(rng.choice(pool) for _ in range(rng.choice([10, 12]))) + rng.choice("#@!$%*") + assets.rdigits(rng, 1)
                if re.search(r"[A-Z]", v) and re.search(r"[a-z]", v):
                    return v
        word = rng.choice(["hoamai", "bienxanh", "saigon", "halong", "muaxuan", "hoasen", "trangvang", "sontra", "datviet",
                           "anhduong", "hoaphuong", "thanhdat", "binhyen", "phuongnam", "nangsom", "giobien", "meonho", "cunyeu"])
        word = word.capitalize() if rng.random() < 0.6 else word
        return word + rng.choice("@#!._*") + assets.rdigits(rng, rng.choice([2, 4]))
    if kind == "api_key":
        pool = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
        while True:
            v = rng.choice(KEY_PREFIXES) + "".join(rng.choice(pool) for _ in range(rng.choice([24, 32, 40])))
            if re.search(r"\d", v) and re.search(r"[A-Za-z]", v) and not v.lower().startswith(V.DENIED_KEY_PREFIXES):
                return v
    raise ValueError(kind)


HOW = {
    "NATIONAL_ID": ["as a transaction number on a receipt or bank notice (mã giao dịch)",
                    "as a record or application number on a service portal (mã hồ sơ, số biên nhận)",
                    "as an order or contract number (mã đơn, số hợp đồng)"],
    "PHONE": ["as an order or invoice number (mã đơn hàng, mã hóa đơn)", "as a customer or contract number (mã khách hàng, số hợp đồng)",
              "as a waybill or request number (mã vận đơn, mã yêu cầu)"],
    "CARD_NUMBER": ["as a 16-digit payment reference (mã tham chiếu, mã giao dịch)", "as a waybill number (mã vận đơn)",
                    "as an invoice lookup code (mã tra cứu hóa đơn)"],
    "OLD_NATIONAL_ID": ["as a customer or member number (mã khách hàng, mã hội viên)", "as a receipt or form number (số phiếu, số biên lai)",
                        "as an internal file number (số hồ sơ)"],
    "PASSPORT": ["as a product, model or batch code (mã sản phẩm, mã lô)", "as a booking or voucher code (mã đặt chỗ, mã voucher)"],
    "LICENSE_PLATE": ["as a warehouse, shelf or part code (mã kho, mã linh kiện)", "as a product SKU (mã hàng)"],
    "HEALTH_INSURANCE": ["as a shipping or waybill code (mã vận đơn)", "as a product, lot or serial code in a stock list (mã hàng, số lô, số seri)",
                         "as a clinic's medical record or lab sample code (mã hồ sơ bệnh án, mã mẫu xét nghiệm), a field that is "
                         "plainly not a health insurance card"],
    "TAX_CODE": ["as an order, contract or customer number (mã đơn hàng, số hợp đồng, mã khách hàng)",
                 "as an e-invoice lookup code or receipt number (mã tra cứu hóa đơn, số biên lai)",
                 "as a record or application number (số hồ sơ, mã hồ sơ)"],
}


def gen_confusable(shape, card, rng, taken):
    """A look-alike with the shape of a regex label, its NEG kind, and where it goes."""
    labels, dom = card["labels_required"], card["domain"]
    how = None
    while True:
        if shape == "NATIONAL_ID":  # passes the citizen ID structure check
            c = rng.choice([0, 1, 2, 3])
            yy = rng.randint(30, 99) if c in (0, 1) else rng.randint(0, assets.YEAR % 100)
            v = assets.clean(lambda: rng.choice(sorted(V.PROVINCES)) + str(c) + f"{yy:02d}" + assets.rdigits(rng, 6))
        elif shape == "PHONE":  # a mobile prefix and ten digits
            pre = rng.choice([p for ps in V.FORMATS["mobile_prefixes"].values() for p in ps])
            v = assets.clean(lambda: pre + assets.rdigits(rng, 7))
        elif shape == "CARD_NUMBER":  # sixteen digits that fail the Luhn check
            head = rng.choice(["9704", "4", "5", ""]) if rng.random() < 0.5 else ""
            v = assets.clean(lambda: head + str(rng.randint(1, 9)) + assets.rdigits(rng, 15 - len(head)))
            if V.luhn_ok(v):
                v = v[:-1] + str((int(v[-1]) + 1) % 10)
        elif shape == "OLD_NATIONAL_ID":
            v = assets.clean(lambda: f"{rng.randint(1, 38):02d}" + assets.rdigits(rng, 7))
        elif shape == "PASSPORT":
            v = rng.choice(["SP", "MX", "KH", "LH", "TB", "HH", "C", "N"]) + assets.clean(lambda: assets.rdigits(rng, rng.choice([7, 8])))
        elif shape == "LICENSE_PLATE":
            v = f"{rng.randint(11, 99)}{rng.choice('ABCDEFGHKLMNPSTUVXYZ')}" + assets.clean(lambda: assets.rdigits(rng, rng.choice([4, 5])))
        elif shape == "HEALTH_INSURANCE":  # two letters, 1-5 and twelve digits: a stock, shipping or record code
            v = rng.choice(["SP", "VT", "GH", "PX", "NK", "XK", "MH", "DV", "LO", "BN"]) + str(rng.randint(1, 5)) + \
                assets.clean(lambda: assets.rdigits(rng, 12))
        elif shape == "TAX_CODE":  # ten digits that pass the tax code check, not starting with 0 (no phone shape)
            v = assets.clean(lambda: str(rng.randint(1, 9)) + assets.rdigits(rng, 9))
        else:  # DATE_OF_BIRTH: a date that is not a birth date
            ids = [l for l in labels if l in ID_LABELS]
            if ids:
                lo, hi = (2000, 2015) if ids[0] == "OLD_NATIONAL_ID" else (2016, assets.YEAR - 1)
                how = f"as the issue date (ngày cấp) of the {ids[0]} document, right after its number"
            elif dom == "education":
                lo, hi = 2015, assets.YEAR - 1
                how = "as a date beside the word 'sinh viên' that is not a birth date (enrolment, graduation, a deadline)"
            elif dom in ("hr", "gov"):
                lo, hi = assets.YEAR - 1, assets.YEAR
                how = "as the date of a meeting or activity beside the word 'sinh hoạt' (sinh hoạt chi bộ, sinh hoạt tổ dân phố)"
            else:
                lo, hi = 2018, assets.YEAR
                how = "as the date of an event in the scene (an order, a signing, a visit), with no birth keyword"
            v = f"{rng.randint(1, 28):02d}/{rng.randint(1, 12):02d}/{rng.randint(lo, hi)}"
        if v not in taken and shape in V.lookalike_of(v) and (shape != "NATIONAL_ID" or V.value_error("NATIONAL_ID", v) is None):
            taken.add(v)
            break
    how = how or rng.choice(HOW[shape]) + ", written bare, never as anyone's own identifier"
    return {"shape": shape, "kind": SHAPE_KIND[shape], "value": v, "how": how}


TECH_SHAPES = {"SOCIAL_INSURANCE": 30, "CARD_NUMBER": 25, "IP_ADDRESS": 25, "NATIONAL_ID": 20}  # technical look-alikes
TECH_KIND = {"SOCIAL_INSURANCE": "non_dob_date", "CARD_NUMBER": "non_dob_date", "IP_ADDRESS": "product_code", "NATIONAL_ID": "ref_id"}
TECH_HOW = {"SOCIAL_INSURANCE": "as a Unix time in seconds (ts, time, created_at, exp)",
            "CARD_NUMBER": "as a Unix time in milliseconds (timestamp, ts_ms, eventTime)",
            "IP_ADDRESS": "as a four-part software, firmware or app version or build number (version, build, fw, appVersion)",
            "NATIONAL_ID": "as a numeric job, batch, request or message ID in a log line, JSON field or table column"}
TECH_NOTE = ("Machine-written text: put each CONFUSABLES value where a system writes it, and the ref_id as a request, "
             "trace or commit ID, in machine form.")


def tech_confusable(shape, card, rng, taken):
    """A look-alike that machines write and that has a regex label's shape: a Unix time in seconds (ten
    digits, a social insurance number's shape) or in milliseconds (thirteen digits that pass the Luhn check,
    a card number's), a four-part version number (an IPv4 address), a numeric job ID that passes the
    citizen ID structure."""
    if shape == "NATIONAL_ID":
        return dict(gen_confusable(shape, card, rng, taken), how=TECH_HOW[shape] + ", written bare, never as anyone's own identifier")
    while True:
        if shape == "SOCIAL_INSURANCE":
            v = str(rng.randint(1_700_000_000, 1_790_000_000))  # November 2023 to September 2026
        elif shape == "CARD_NUMBER":
            head = str(rng.randint(170_000_000_000, 179_000_000_000))
            v = next(head + d for d in "0123456789" if V.luhn_ok(head + d))
        else:
            v = f"{rng.randint(1, 24)}.{rng.randint(0, 40)}.{rng.randint(0, 20)}.{rng.randint(1, 250)}"
        if v not in taken and shape in V.lookalike_of(v):
            taken.add(v)
            return {"shape": shape, "kind": TECH_KIND[shape], "value": v,
                    "how": TECH_HOW[shape] + ", written bare, never as anyone's own identifier"}


def tech_ref(rng):
    """A machine-made reference: a UUID, a trace ID, a commit hash or a request ID."""
    hexs = lambda n: "".join(rng.choice("0123456789abcdef") for _ in range(n))
    kind = rng.choice(["uuid", "trace", "sha1", "req"])
    if kind == "uuid":
        return f"{hexs(8)}-{hexs(4)}-4{hexs(3)}-{rng.choice('89ab')}{hexs(3)}-{hexs(12)}"
    return hexs(32) if kind == "trace" else hexs(40) if kind == "sha1" else "req_" + hexs(16)


def dual_role(pack, card, p, rng, notes):
    """Since 1 July 2025 a citizen's tax code, and since 1 August 2025 their social insurance number, is
    the citizen ID number. About 30% of such values in the fill say so, and all where the scenario does. A
    card with the 9-digit ID shows an old record, which holds the old numbers."""
    nid = p["values"].get("NATIONAL_ID")
    if not nid or p["nationality"] != assets.VIET or assets.AGE(p) < 18 or "OLD_NATIONAL_ID" in card["labels_required"]:
        return 0
    forced, n = bool(re.search(r"là số định danh", card["scenario"])), 0
    if "TAX_CODE" in pack and pack["TAX_CODE"] != nid and (forced or rng.random() < 0.3):
        pack["TAX_CODE"] = nid
        notes.append("The personal tax code is the citizen ID number, as it has been since 1 July 2025: tag it NATIONAL_ID+TAX_CODE.")
        n += 1
    if "SOCIAL_INSURANCE" in pack and "HEALTH_INSURANCE" not in pack and pack["SOCIAL_INSURANCE"] != nid and (forced or rng.random() < 0.3):
        pack["SOCIAL_INSURANCE"] = nid
        notes.append("The social insurance number is the citizen ID number, as it has been since 1 August 2025: "
                     "tag it NATIONAL_ID+SOCIAL_INSURANCE.")
        n += 1
    return n


def fill_blocks(pack, card, rng, taken, notes, technical=False):
    """The SECRETS and CONFUSABLES blocks the card asks for; technical look-alikes on a technical card."""
    if card.get("secrets_required"):
        secrets = {}
        for k in card["secrets_required"]:
            while True:  # long secrets are never reused; an expiry date, CVV or PIN may repeat, as in life
                v = gen_secret(k, card["scenario"], rng)
                if (k in ("card_expiry", "cvv", "pin") or v not in taken) and V.SECRET_RE[k].match(v):
                    taken.add(v)
                    secrets[k] = v
                    break
        pack["SECRETS"] = secrets
    if card.get("confusables_required"):
        make = tech_confusable if technical else gen_confusable
        pack["CONFUSABLES"] = [make(s, card, rng, taken) for s in card["confusables_required"]]
    if card["density"] == "zero" and ("SECRETS" in pack or "CONFUSABLES" in pack):
        notes.append("Write the SECRETS and CONFUSABLES values exactly as given; the other look-alikes may be restyled.")


def assemble_fill(cards, picker, side, rng, taken, technical=frozenset()):
    """Persona, other people and pack for each card, as assets.assemble does, plus the fill blocks. Cards
    whose id is in technical get a machine-made ref_id and technical confusables."""
    rows, duals = [], 0
    for c, sc, model, split in cards:
        if c["density"] == "zero":
            pack = assets.lookalike_pack(c, rng)
            notes = []
            tech = c["axis_card_id"] in technical
            if tech:
                pack["ref_id"] = tech_ref(rng)
                notes.append(TECH_NOTE)
            if c.get("disclosed_example"):
                notes.append("Include 1-2 format-example or sample-data PII-shaped values tagged disclosed: false (no disclosed PII).")
            elif c["length"] == "short" and c["fmt"] in ("chat_turn", "sms_zalo") and rng.random() < assets.CFG.get("ultra_short_share", 0):
                notes.append("Keep this message very brief (10-25 words), like a real quick chat or SMS.")
            fill_blocks(pack, c, rng, taken, notes, tech)
            if notes:
                pack["notes"] = notes
            rows.append({"card": c, "scenario": sc, "persona": None, "pack": pack, "pool": split, "model": model, "others": []})
            continue
        p = picker.pick(c, sc, side)
        others = picker.others(c, sc, p, side)
        (lo, hi), gender, _ = assets.role_hint(sc, c)
        role = (sc.get("role") or {}).get("persona") or {}
        fits = lo <= assets.AGE(p) <= hi and gender in (None, p["gender"]) and (not role.get("nationality") or p["nationality"] != assets.VIET)
        pack = assets.build_pack(c, p, rng, "vp-" + c["axis_card_id"].split("-", 1)[1], others, role.get("who") if fits else None)
        notes = pack.pop("notes", [])
        duals += dual_role(pack, c, p, rng, notes)
        fill_blocks(pack, c, rng, taken, notes)
        if notes:
            pack["notes"] = notes
        rows.append({"card": c, "scenario": sc, "persona": p, "pack": pack, "pool": split, "model": model, "others": others})
    return rows, duals


def bank_values(bank):
    """Every value in the persona bank, as written and as digits, so that no look-alike or secret repeats one."""
    out = set()

    def add(v):
        if isinstance(v, dict):
            for x in v.values():
                add(x)
        elif isinstance(v, list):
            for x in v:
                add(x)
        elif isinstance(v, str):
            out.update({v, V.digits(v)})
            if v.startswith("+84"):
                out.add("0" + V.digits(v)[2:])
            m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", v)
            if m:
                out.add(f"{m.group(3)}/{m.group(2)}/{m.group(1)}")
    for p in bank:
        add(p["values"])
        add(p.get("org") or {})
    out.discard("")
    return out


# ---------------------------------------------------------------- plan: report and command
def fill_report(P, rows, rec, lab, sec, nds, duals, sc_use, notes, batches, attempts):
    us, spc = P.us, P.spc
    new = collections.Counter((r["model"], r["pool"]) for r in rows)
    out = ["# Fill plan coverage", "",
           f"{len(rows)} new cards for release v0.1, on top of {len(us)} generated records and kept cards. "
           "Written by `dataset/tools/fill_plan.py plan`; the split of every scenario and earlier record is in "
           "`partition.json`.", "", "## Records per model and split", "",
           "Existing (generated and kept) + new = cell.", "", "| Model | dev | test | test_ood | Total |", "|---|---|---|---|---|"]
    for m in CELLS:
        out.append(f"| {MODELS[m]} | " + " | ".join(f"{rec[(m, sp)]} + {new[(m, sp)]} = {rec[(m, sp)] + new[(m, sp)]}" for sp in SPLITS)
                   + f" | {sum(rec[(m, sp)] + new[(m, sp)] for sp in SPLITS)} |")
    out.append("| total | " + " | ".join(str(sum(rec[(m, sp)] + new[(m, sp)] for m in CELLS)) for sp in SPLITS)
               + f" | {sum(rec.values()) + len(rows)} |")
    out += ["", f"Each split is sampled with up to {ATTEMPTS} seeds and the first whose cards meet every target is kept: "
            + ", ".join(f"{sp} seed {attempts[sp]}" for sp in SPLITS) + "."]

    planned = {sp: collections.Counter() for sp in SPLITS}
    scen_of = {sp: collections.defaultdict(set) for sp in SPLITS}
    for u, (l, _) in zip(us, P.contrib):
        sp = P.split_of(P.side, u)
        for x in l:
            scen_of[sp][x].add(u["sc"])
    for r in rows:
        for l in r["card"]["labels_required"]:
            if l in REGEX:
                planned[r["pool"]][l] += 1
                scen_of[r["pool"]][l].add(r["scenario"]["id"])
    out += ["", "## Regex labels", "",
            "Disclosed, person-owned spans: those in the generated records (kept cards estimated at the label's "
            "spans per card), plus the new cards requiring the label times its spans per card. Target is the "
            "floor of GENERATION_GUIDELINE.md §12 plus 15%. Scenarios: distinct scenarios carrying the label in "
            "the split (at least 6 wanted).", "",
            "| Label | spans/card | dev: have + cards → est. / target (scenarios) | test | test_ood |", "|---|---|---|---|---|"]
    low = []
    for l in REGEX:
        cells = []
        for sp in SPLITS:
            est = lab[sp][l] + planned[sp][l] * spc[l]
            bad = est < target(sp, l) or (l in RARE and len(scen_of[sp][l]) < MIN_SCENARIOS)
            if bad:
                low.append(f"{l} in {sp}")
            cells.append(f"{lab[sp][l]:.0f} + {planned[sp][l]} → {est:.0f} / {target(sp, l)} ({len(scen_of[sp][l])}){' **LOW**' if bad else ''}")
        out.append(f"| {l} | {spc[l]:.2f} | " + " | ".join(cells) + " |")

    sec_new = {sp: collections.Counter(k for r in rows if r["pool"] == sp for k in r["card"].get("secrets_required", [])) for sp in SPLITS}
    out += ["", "## Secrets", "", "Secret spans in the generated records plus new cards requiring the kind. Target: floor 25 plus 15% "
            "in dev and test; test_ood has no floor.", "", "| Kind | dev | test | test_ood |", "|---|---|---|---|"]
    for k in SECRET_KINDS:
        cells = []
        for sp in SPLITS:
            est = sec[sp][k] + sec_new[sp][k]
            bad = est < secret_target(sp)
            if bad:
                low.append(f"secret {k} in {sp}")
            cells.append(f"{sec[sp][k]} + {sec_new[sp][k]} = {est} / {secret_target(sp)}{' **LOW**' if bad else ''}")
        out.append(f"| {k} | " + " | ".join(cells) + " |")

    out += ["", "## Rare labels per PII card", "",
            f"Rare labels: {', '.join(RARE)}. At most {RARE_CAP['short']} on a short or medium card, {RARE_CAP['long']} on a long one.", ""]
    for sp in SPLITS:
        pii = [r for r in rows if r["pool"] == sp and r["persona"]]
        k = [sum(l in RARE for l in r["card"]["labels_required"]) for r in pii]
        by_m = []
        for m in CELLS:
            mk = [sum(l in RARE for l in r["card"]["labels_required"]) for r in pii if r["model"] == m]
            by_m.append(f"{m} {sum(mk) / max(1, len(mk)):.2f} ({sum(mk)} on {len(mk)} cards)")
        out.append(f"- {sp}: mean {sum(k) / max(1, len(k)):.2f}, max {max(k, default=0)}, "
                   f"distribution {dict(sorted(collections.Counter(k).items()))}; by model: {'; '.join(by_m)}")
    tb = {sp: [r for r in rows if r["pool"] == sp and any(l in TIER_B for l in r["card"]["labels_required"])] for sp in SPLITS}
    out += ["", "## Keyword-free cards", ""]
    out += [f"- {sp}: `ctx_kw: none` on {sum(r['card']['ctx_kw'] == 'none' for r in tb[sp])} of {len(tb[sp])} new cards with a "
            f"Tier B label ({100 * sum(r['card']['ctx_kw'] == 'none' for r in tb[sp]) / max(1, len(tb[sp])):.0f}%, target "
            f"{100 * CTX_NONE[sp]:.0f}%)" for sp in SPLITS]
    shapes = collections.Counter(s for r in rows for s in r["card"].get("confusables_required", []))
    pii_rows = [r for r in rows if r["persona"]]
    free_rows = [r for r in rows if not r["persona"]]
    out += ["", "## Confusables, forms and dual roles", "",
            f"- PII cards with a confusable: {sum(bool(r['card'].get('confusables_required')) for r in pii_rows)} of {len(pii_rows)}; "
            f"PII-free cards with two: {sum(len(r['card'].get('confusables_required', [])) == 2 for r in free_rows)} of {len(free_rows)}",
            "- Confusable shapes: " + ", ".join(f"{s} {shapes[s]}" for s in SHAPES),
            "- Extra forms on new cards: " + ", ".join(f"{f} {sum(f in r['card']['form_targets'] for r in rows)}" for f in FORM_EXTRA),
            f"- Packs whose TAX_CODE or SOCIAL_INSURANCE is the citizen ID number (dual role): {duals}",
            "- test_ood cards by held-out value: " + ", ".join(
                f"{a.lstrip('_')}={v} {sum(1 for r in rows if r['pool'] == 'test_ood' and (r['card'].get(a) == v if a != '_form' else v in r['card']['form_targets']))}"
                for a, v in HOLD_ITEMS)]
    over = [s for s, n in sc_use.items() if n > MAX_USES]
    side = {sid: (P.scen[sid].get("side") or P.side.get(sid, "held")) for sid in P.scen}
    new_sc = collections.Counter(r["scenario"]["id"] for r in rows)
    cross = sorted({r["scenario"]["id"] for r in rows if (side[r["scenario"]["id"]] == "dev") != (r["pool"] == "dev")})
    out += ["", "## Scenarios", "",
            f"- New cards use {len(new_sc)} scenarios ({sum(1 for s in new_sc if P.scen[s].get('side'))} of them new); the most used "
            f"scenario now has {max(sc_use.values())} cards (cap {MAX_USES}); over the cap: {over or 'none'}",
            f"- Scenarios whose cards fall on the wrong side: {cross or 'none'}"]
    used_before = {u["persona"] for u in us if u["persona"]}
    dev_p = {u["persona"] for u in us if u["persona"] and P.split_of(P.side, u) == "dev"} | {r["persona"]["persona_id"] for r in rows if r["persona"] and r["pool"] == "dev"}
    held_p = {u["persona"] for u in us if u["persona"] and P.split_of(P.side, u) != "dev"} | {r["persona"]["persona_id"] for r in rows if r["persona"] and r["pool"] != "dev"}
    mine = {r["persona"]["persona_id"] for r in rows if r["persona"]}
    misfit = collections.Counter()
    for r in pii_rows:  # the picker gives way on age, gender or nationality only when no persona owns the identifiers
        p, sc = r["persona"], r["scenario"]
        (lo, hi), gender, _ = assets.role_hint(sc, r["card"])
        nat = ((sc.get("role") or {}).get("persona") or {}).get("nationality")
        misfit.update(w for w, bad in (("age", not lo <= assets.AGE(p) <= hi), ("gender", gender not in (None, p["gender"])),
                                       ("nationality", bool(nat) and p["nationality"] == assets.VIET)) if bad)
    out += ["", "## Personas", "",
            f"- New cards use {len(mine)} personas, {len(mine - used_before)} of them never used before",
            f"- Personas used on both sides (dev and held), earlier records included: {len(dev_p & held_p)}; "
            f"among them used by a new card: {len((dev_p & held_p) & mine)}",
            f"- Personas outside their scenario's role, of {len(pii_rows)} PII cards: "
            + (", ".join(f"{w} {k}" for w, k in sorted(misfit.items())) or "none") + " (at most 5% wanted)"]
    if sum(misfit.values()) > 0.05 * len(pii_rows):
        low.append("personas outside their scenario's role")
    per_model = collections.Counter(name.rsplit("_", 2)[0] for name, _ in batches)
    out += ["", "## Batches", "", "- " + ", ".join(f"{m}: {per_model[m]} (`{m}_fill_001`-`{m}_fill_{per_model[m]:03d}`)" for m in MODELS),
            "- Pilots: `_fill_001` dev, `_fill_002` test, `_fill_003` test_ood for each model, all short or medium."]
    if low:
        out += ["", "## Below target", ""] + [f"- {x}" for x in low]
    if notes:
        out += ["", "## Notes", ""] + [f"- {n} ({k} cards)" for n, k in sorted(collections.Counter(notes).items())]
    return "\n".join(out) + "\n", low


def cmd_plan(out):
    out = Path(out) if Path(out).is_absolute() else WS / out
    if out.exists():
        sys.exit(f"{out} exists. The fill plan is written once, to a new directory.")
    assets.CFG["form_extra"] = dict(FORM_EXTRA)
    us, scen = units(), all_scenarios()
    P = Partition(us, scen)
    side_of = lambda sid: scen[sid].get("side") or P.side.get(sid, "held")
    rec, lab, sec = P.tally(P.side)
    need = P.need_cards(lab)
    hold_dom = set(assets.CFG["holdouts"]["domain"])
    scs = {"dev": [s for s in scen.values() if side_of(s["id"]) == "dev" and s["domain"] not in hold_dom],
           "test": [s for s in scen.values() if side_of(s["id"]) == "held" and s["domain"] not in hold_dom],
           "test_ood": [s for s in scen.values() if side_of(s["id"]) == "held"]}
    sc_use = P.uses()
    seen_specs = {astra_plan.card_spec(c) for p in (SEED, SEED / "astra") for c in read(p / "cards.json")}
    notes, cards, nds, samplers, attempts = [], {}, {}, [], {}
    for sp in SPLITS:  # test before test_ood, which can also use the held-out domain's scenarios
        cells = {m: CELLS[m][sp] - rec[(m, sp)] for m in CELLS}
        pii = sum(n - round(PII_FREE * n) for n in cells.values())
        best = None
        for attempt in range(ATTEMPTS):  # a seed whose cards fall a card or two short of a target is passed over
            nd = Need(sp, {l: need[sp][l] for l in REGEX},
                      {k: max(0, secret_target(sp) - sec[sp][k]) for k in SECRET_KINDS}, sum(cells.values()), pii)
            use, specs, nts = collections.Counter(sc_use), set(seen_specs), list(notes)
            got, S = sample_split(sp, cells, nd, scs[sp], use, specs, nts, attempt)
            short = sum(max(0, v) for v in nd.rem.values()) + sum(max(0, v) for v in nd.sec_rem.values())
            if best is None or short < best[0]:
                best = (short, attempt, nd, got, S, use, specs, nts)
            if not short:
                break
        _, attempts[sp], nds[sp], got, S, sc_use, seen_specs, notes = best
        samplers += list(S.values())
        cards[sp] = [({"axis_card_id": f"ac-fill-{ID_TAG[sp]}-{i:06d}", **c}, sc, m, sp) for i, (c, sc, m) in enumerate(got, 1)]

    bank = assets.read_bank()
    picker = assets.PersonaPicker(bank, random.Random("fill-personas"))
    used = {"dev": set(), "held": set()}
    for u in us:
        if u["persona"]:
            picker.use[u["persona"]] += 1
            used["dev" if P.split_of(P.side, u) == "dev" else "held"].add(u["persona"])
    taken, prng = bank_values(bank), random.Random("fill-packs")
    picker.by_split = {"dev": [p for p in bank if p["persona_id"] not in used["held"]]}
    rows, duals = assemble_fill(cards["dev"], picker, "dev", prng, taken)
    used["dev"] |= {r["persona"]["persona_id"] for r in rows if r["persona"]}
    picker.by_split["held"] = [p for p in bank if p["persona_id"] not in used["dev"]]
    more, d2 = assemble_fill(cards["test"] + cards["test_ood"], picker, "held", prng, taken)
    rows, duals = rows + more, duals + d2

    brng, batches = random.Random("fill-batches"), []
    for m in MODELS:
        regimes = [("short", "medium")] + ([("long", "xlong")] if m != "astra" else [])
        groups = []
        for sp in SPLITS:
            for ri, lengths in enumerate(regimes):
                mine = [r for r in rows if r["model"] == m and r["pool"] == sp and r["card"]["length"] in lengths]
                groups.append((ri, assets.make_batches(mine, brng, capacity=CAPACITY[m])))
        pilots = [g[0] for ri, g in groups if ri == 0 and g]
        rest = [b for ri, g in groups for i, b in enumerate(g) if ri or i]
        for n, batch in enumerate(pilots + rest, 1):
            name = f"{m}_fill_{n:03d}"
            for r in batch:
                r["batch"] = name
            batches.append((name, batch))

    S_all = assets.Sampler(random.Random(0), [], None, len(rows))
    for r in rows:
        S_all.commit(r["card"], r["scenario"])
    S_all.fmt_fallback = sum(S.fmt_fallback for S in samplers)
    report, low = fill_report(P, rows, rec, lab, sec, nds, duals, sc_use, notes, batches, attempts)
    generic = assets.coverage_report(rows, S_all, [], "Axis coverage of the new cards")

    write_plan(out, batches, brng, report, generic, {"partition.json": P.to_json()})
    print(f"wrote {sum(len(b) for _, b in batches)} cards in {len(batches)} batches to {out}")
    print("below target: " + (", ".join(low) if low else "nothing"))
    return 1 if low else 0


def write_plan(out, batches, brng, report, generic, extra=None):
    """Writes a plan directory: batches/, cards.json, packs.json, personas.json, assignments.json,
    coverage_report.md and the extra files given."""
    out.mkdir(parents=True)
    (out / "batches").mkdir()
    dump = lambda name, obj: (out / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for name, batch in batches:
        text = "Write one record per item below, in order.\n\n" + assets.spare_values(brng) + "\n\n" + \
               "\n".join(assets.item_text(r["card"], r["persona"], r["pack"]) for r in batch)
        (out / "batches" / f"{name}.txt").write_text(text, encoding="utf-8")
    order = [r for _, b in batches for r in b]
    for name, obj in (extra or {}).items():
        dump(name, obj)
    dump("cards.json", [r["card"] for r in order])
    dump("packs.json", {r["card"]["axis_card_id"]: r["pack"] for r in order})
    personas = {}
    for r in order:
        if r["persona"]:
            personas[r["persona"]["persona_id"]] = {k: v for k, v in r["persona"].items() if k not in ("values", "org", "split")}
    dump("personas.json", list(personas.values()))
    dump("assignments.json", [{"axis_card_id": r["card"]["axis_card_id"], "scenario_id": r["scenario"]["id"],
                               "persona_id": r["persona"]["persona_id"] if r["persona"] else None, "pool": r["pool"],
                               "model": model_id(r["model"], r["batch"]), "batch": r["batch"]} for r in order])
    (out / "coverage_report.md").write_text(report + "\n" + generic.replace("# Axis coverage", "## Axis coverage", 1)
                                            .replace("\n## ", "\n### "), encoding="utf-8")


def cmd_partition():
    print(Partition(units(), all_scenarios()).report())
    return 0


# ---------------------------------------------------------------- top-up
TOPUP = DS / "topup"
TOPUP_MODEL = "fable"
TOPUP_LENGTHS = {"short": 50, "medium": 50}  # one batch regime; at most RARE_CAP["medium"] rare labels a card
TECH_CARDS = {"dev": 12, "test": 36, "test_ood": 12}  # PII-free cards in technical formats, for over-redaction
TECH_FMTS = ("log", "json", "table_csv")  # and code, a held-out format, on test_ood
MIN_YIELD_N = 15  # fill cards a per-label yield needs; below it the model's pooled yield over the rare labels


def release_units():
    """Every card of the release: the generated seed records and kept cards of partition.json, the fill cards
    and, once written, the top-up cards of both top-ups, each with its model, split, scenario, persona and card, and its
    record once the output is on disk. A kept batch in MOVED counts under the model that writes it."""
    plans = [SEED, SEED / "astra", DS / "fill"] + [p for p in (TOPUP, TOPUP2) if (p / "assignments.json").exists()]
    cards, persona = {}, {}
    for p in plans:
        cards.update({c["axis_card_id"]: c for c in read(p / "cards.json")})
        persona.update({a["axis_card_id"]: a["persona_id"] for a in read(p / "assignments.json")})
    us = {(r["axis_card_id"], MODELS[MOVED[r["batch"]]] if r["batch"] in MOVED else r["model"]):
          {"split": r["split"], "sc": r["scenario_id"]} for r in read(DS / "fill" / "partition.json")["records"]}
    for p in plans[2:]:
        us.update({(a["axis_card_id"], a["model"]): {"split": a["pool"], "sc": a["scenario_id"]}
                   for a in read(p / "assignments.json")})
    for (cid, m), u in us.items():
        u.update(card=cards[cid], model=m, persona=persona.get(cid), record=None)
    for f in sorted(WS.glob("*2026*/*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            key = (rec["provenance"]["axis_card_id"], rec["provenance"]["model"])
            if key not in us:  # outputs of the retired Astra batches are not part of the release
                continue
            if us[key]["record"] is not None:
                sys.exit(f"{key[0]} ({key[1]}): two outputs on disk, the second in {f.relative_to(WS)}")
            us[key]["record"] = rec
    return list(us.values())


def yields(us):
    """Disclosed person-owned spans per required regex label, per model and label, on the model's fill and
    top-up records (prompt v3, cards planned as a top-up card is). The seed records yield more and are left
    out. Returns (yield, cards), cards negative where the pooled yield stands in."""
    tot, n = collections.Counter(), collections.Counter()
    for u in us:
        if u["record"] is None or not u["card"]["axis_card_id"].startswith(("ac-fill-", "ac-topup-")):
            continue
        have = collections.Counter(l for s in u["record"]["spans"] for l in span_labels(s))
        for l in u["card"]["labels_required"]:
            if l in REGEX:
                tot[(u["model"], l)] += have[l]
                n[(u["model"], l)] += 1
    out = {}
    for m in {u["model"] for u in us}:
        pn = sum(n[(m, l)] for l in RARE)
        pooled = sum(tot[(m, l)] for l in RARE) / pn if pn else 1.0
        for l in REGEX:
            out[(m, l)] = (tot[(m, l)] / n[(m, l)], n[(m, l)]) if n[(m, l)] >= MIN_YIELD_N else (pooled, -n[(m, l)])
    for m, old in REPLACES.items():  # a model with no fill records yet: the yields of the model it replaced
        if (m, REGEX[0]) in out and not any(n[(m, l)] for l in REGEX) and (old, REGEX[0]) in out:
            out.update({(m, l): out[(old, l)] for l in REGEX})
    return out


def topup_need(us, margin):
    """What the release lacks: spans per split and regex label on disk, the estimate for the cards not yet
    generated at their model's yield, the Fable slots (cards requiring the label) that reach the floor
    times the margin, and the secrets per kind short of the secret floor times the margin."""
    T = {"rate": yields(us), "left": collections.Counter()}
    for k in ("have", "pend", "sec_have", "sec_pend"):
        T[k] = {sp: collections.Counter() for sp in SPLITS}
    for u in us:
        sp = u["split"]
        if u["record"] is not None:
            T["have"][sp].update(l for s in u["record"]["spans"] for l in span_labels(s) if l in REGEX)
            T["sec_have"][sp].update(x["kind"] for x in u["record"].get("secrets", []))
            continue
        T["left"][(u["model"], sp)] += 1
        for l in u["card"]["labels_required"]:
            if l in REGEX:
                T["pend"][sp][l] += T["rate"][(u["model"], l)][0]
        T["sec_pend"][sp].update(u["card"].get("secrets_required", []) + [k for k in u["card"]["negatives_required"] if k == "otp"])
    T["goal"] = {sp: {l: math.ceil(FLOOR[sp][l] * margin) for l in REGEX} for sp in SPLITS}
    T["proj"] = {sp: {l: T["have"][sp][l] + T["pend"][sp][l] for l in REGEX} for sp in SPLITS}
    T["slots"] = {sp: {l: math.ceil((T["goal"][sp][l] - T["proj"][sp][l]) / T["rate"][(MODELS[TOPUP_MODEL], l)][0])
                       for l in REGEX if T["goal"][sp][l] > T["proj"][sp][l]} for sp in SPLITS}
    T["sec_goal"] = {sp: math.ceil(SECRET_FLOOR[sp] * margin) for sp in SPLITS}
    T["sec_short"] = {sp: {k: max(0, T["sec_goal"][sp] - T["sec_have"][sp][k] - T["sec_pend"][sp][k]) for k in SECRET_KINDS}
                      for sp in SPLITS}
    return T


def topup_pools(scen):
    """The scenarios a top-up card of each split may use: the split's side, and the held-out domain only on
    test_ood (as in the fill plan)."""
    part = read(DS / "fill" / "partition.json")["scenarios"]
    hold_dom = set(assets.CFG["holdouts"]["domain"])
    side = lambda s: s.get("side") or part.get(s["id"], "held")
    return {sp: [s for s in scen.values() if (side(s) == "dev") == (sp == "dev") and (sp == "test_ood" or s["domain"] not in hold_dom)]
            for sp in SPLITS}


def can_carry(s, label, split):
    """A card on scenario s can require label: the scenario lists it, or a format it may use carries it
    (the held-out formats only on test_ood)."""
    hold = set(assets.CFG["holdouts"]["fmt"])
    return label in s["labels"] or any(label in assets.CFG["fmt_labels"].get(f, [])
                                       for f in s["fmts"] if split == "test_ood" or f not in hold)


def pack(slots, scs, use, split):
    """An estimate of the cards that carry the slots: each card goes to the PII scenario with room that
    carries the most still-needed labels (at most RARE_CAP['medium'], the largest needs first). Returns the
    cards as (scenario id, labels) and the slots no scenario has room for. Updates use."""
    rem, cards = dict(slots), []
    while any(v > 0 for v in rem.values()):
        best = None
        for s in scs:
            if s["pii_free"] or use[s["id"]] >= MAX_USES:
                continue
            ls = sorted((l for l in rem if rem[l] > 0 and can_carry(s, l, split)), key=lambda l: (-rem[l], l))
            ls = ls[:RARE_CAP["medium"]]
            if ls:
                key = (len(ls), sum(rem[l] for l in ls), MAX_USES - use[s["id"]], s["id"])
                if best is None or key > best[0]:
                    best = (key, s["id"], ls)
        if best is None:
            break
        _, sid, ls = best
        cards.append((sid, ls))
        use[sid] += 1
        for l in ls:
            rem[l] -= 1
    return cards, {l: v for l, v in rem.items() if v > 0}


def pack_values(path):
    """The secrets and look-alikes of a plan's packs, so that no top-up value repeats one."""
    out = set()
    for pk in read(path).values():
        out.update(pk.get("SECRETS", {}).values())
        out.update(c["value"] for c in pk.get("CONFUSABLES", []))
    return out


def sample_topup(T, scs, sc_use, seen_specs):
    """The top-up cards of each split: Fable only, PII cards only, short or medium. From the packing
    estimate up, the fewest cards for which one of ATTEMPTS seeds covers every rare-label slot and secret;
    failing that, the best seed at twice the estimate. test before test_ood, which share the held scenarios."""
    cards, nds, notes, tried, samplers = {}, {}, [], {}, []
    for sp in SPLITS:
        want = T["slots"][sp]
        if not any(l in RARE for l in want):
            cards[sp], tried[sp] = [], None
            continue
        n0, best = max(1, len(pack(want, scs[sp], collections.Counter(sc_use), sp)[0])), None
        for n in range(n0, 2 * n0 + 1):
            for attempt in range(ATTEMPTS):
                nd = Need(sp, {l: want.get(l, 0) for l in REGEX}, dict(T["sec_short"][sp]), n, n)
                use, specs, nts = collections.Counter(sc_use), set(seen_specs), list(notes)
                got, S = sample_split(sp, {TOPUP_MODEL: n}, nd, scs[sp], use, specs, nts, attempt,
                                      pii_free=0, lengths=TOPUP_LENGTHS, seed="topup")
                short = sum(max(0, nd.rem[l]) for l in RARE) + sum(max(0, v) for v in nd.sec_rem.values())
                if best is None or (short, n) < best[0][:2]:
                    best = ((short, n, attempt), nd, got, S, use, specs, nts)
                if not short:
                    break
            if not best[0][0]:
                break
        (short, n, attempt), nds[sp], got, S, sc_use, seen_specs, notes = best
        tried[sp] = (n0, n, attempt)
        samplers += list(S.values())
        cards[sp] = [({"axis_card_id": f"ac-topup-{ID_TAG[sp]}-{i:06d}", **c}, sc, m, sp) for i, (c, sc, m) in enumerate(got, 1)]
    return cards, nds, notes, tried, samplers, sc_use, seen_specs


def gen_tech_card(S, nd, rng, hold_count, seen_specs):
    """A PII-free card in a technical format (TECH_FMTS; on test_ood, code or the held-out domain), with
    three technical look-alikes (TECH_SHAPES) and a ref_id."""
    hold, fmts = None, set(TECH_FMTS)
    if nd.split == "test_ood":
        items = [h for h in HOLD_ITEMS if h == ("fmt", "code") or h[0] == "domain"]
        hold = min(items, key=lambda h: (hold_count[h], HOLD_ITEMS.index(h)))
        fmts = {"code"} if hold == ("fmt", "code") else fmts
    cands = [s for s in candidates(S, True, hold=hold) if fmts & set(fmts_for(s, None, hold))]
    if not cands:
        sys.exit(f"{nd.split}: no PII-free scenario with room in {sorted(fmts)} (hold {hold})")
    S.pii, S.must_secret = False, None
    S.fmt_allow = fmts & {f for s in cands for f in s["fmts"]}
    fixed = {"density": "zero", **({hold[0]: hold[1]} if hold else {})}
    if "fmt" not in fixed:  # the formats in turn, so that logs are not left to their small share of the mix
        fixed["fmt"] = min(S.fmt_allow, key=lambda f: (S.count["fmt"][f], TECH_FMTS.index(f)))
    for i in range(60):
        if i == 30 and hold != ("fmt", "code"):
            fixed.pop("fmt")
        got = S.card(fixed)
        if got and finish(S, nd, rng, got[0], got[1], None, None, seen_specs, shape_pool=TECH_SHAPES, n_shapes=3):
            if "ref_id" not in got[0]["negatives_required"]:
                got[0]["negatives_required"].append("ref_id")
            return got[0], got[1], hold
    sys.exit(f"{nd.split}: no technical card could be sampled (hold {hold})")


def sample_tech(scs, sc_use, seen_specs, start):
    """TECH_CARDS technical PII-free cards per split, numbered after the split's other top-up cards. test
    before test_ood, which share the held scenarios. Updates sc_use and seen_specs."""
    out, samplers = {}, []
    for sp in SPLITS:
        n = TECH_CARDS[sp]
        nd = Need(sp, {l: 0 for l in REGEX}, {k: 0 for k in SECRET_KINDS}, n, 0)
        S = FillSampler(random.Random(f"topup-tech-{sp}"), scs[sp], sp, n, TOPUP_MODEL, nd, sc_use)
        S.lengths = TOPUP_LENGTHS
        hold_count, got = collections.Counter(), []
        for _ in range(n):
            c, sc, hold = gen_tech_card(S, nd, S.rng, hold_count, seen_specs)
            commit(S, nd, c, sc, hold, hold_count)
            got.append((c, sc))
        samplers.append(S)
        out[sp] = [({"axis_card_id": f"ac-topup-{ID_TAG[sp]}-{start[sp] + i:06d}", **c}, sc, TOPUP_MODEL, sp)
                   for i, (c, sc) in enumerate(got, 1)]
    return out, samplers


def topup_report(T, rows, nds, tried, sc_use, notes, duals, batches, scen, us, margin, technical=frozenset()):
    yl = {l: T["rate"][(MODELS[TOPUP_MODEL], l)][0] for l in REGEX}
    n_sp = collections.Counter(r["pool"] for r in rows)
    fab = collections.Counter(u["split"] for u in us if u["model"] == MODELS[TOPUP_MODEL])
    out = ["# Fable top-up coverage", "",
           f"{len(rows)} Fable cards on top of the {len(us)} cards of the seed and fill plans, for the regex labels the "
           "fill leaves under the floors of GENERATION_GUIDELINE.md §12. Written by `dataset/tools/fill_plan.py topup "
           f"--write`; the target is the floor times {margin:g}.", "",
           "Records on disk when it was written: " + str(sum(u["record"] is not None for u in us)) + "; cards not yet generated: "
           + ", ".join(f"{m} {sp} {k}" for (m, sp), k in sorted(T["left"].items())) + ". Those count at their model's "
           "yield on its fill records, and the top-up cards at Fable's.", "", "## Cards per split", "",
           "| Split | Cards | Batches | Fable records after the top-up | Split after the top-up |", "|---|---:|---:|---:|---:|"]
    total_sp = collections.Counter(u["split"] for u in us)
    nb = collections.Counter(next(r["pool"] for r in b) for _, b in batches)
    for sp in SPLITS:
        out.append(f"| {sp} | {n_sp[sp]} | {nb[sp]} | {fab[sp]} + {n_sp[sp]} = {fab[sp] + n_sp[sp]} | "
                   f"{total_sp[sp]} + {n_sp[sp]} = {total_sp[sp] + n_sp[sp]} |")
    out.append(f"| total | {len(rows)} | {len(batches)} | {sum(fab.values()) + len(rows)} | {len(us) + len(rows)} |")
    out += ["", "Cards per split: " + "; ".join(f"{sp} {tried[sp][1]} (packing estimate {tried[sp][0]}, seed {tried[sp][2]})"
                                                 for sp in SPLITS if tried[sp]) + "."]
    planned = {sp: collections.Counter() for sp in SPLITS}
    scen_of = {sp: collections.defaultdict(set) for sp in SPLITS}
    for r in rows:
        for l in r["card"]["labels_required"]:
            if l in REGEX:
                planned[r["pool"]][l] += 1
                scen_of[r["pool"]][l].add(r["scenario"]["id"])
    out += ["", "## Regex labels", "",
            "Disclosed person-owned spans: on disk + estimate for the pending cards = projected; then + top-up cards requiring the "
            "label (slots asked) × Fable's yield → estimate / target. Scenarios: distinct scenarios of the top-up cards with the label.", "",
            "| Label | Fable yield | dev | test | test_ood |", "|---|---:|---|---|---|"]
    low = []
    for l in REGEX:
        cells = []
        for sp in SPLITS:
            est = T["proj"][sp][l] + planned[sp][l] * yl[l]
            bad = est < T["goal"][sp][l]
            if bad:
                low.append(f"{l} in {sp}")
            add = f" + {planned[sp][l]} ({T['slots'][sp].get(l, 0)}) → {est:.0f}" if planned[sp][l] or T["slots"][sp].get(l) else ""
            sc = f" ({len(scen_of[sp][l])})" if planned[sp][l] else ""
            cells.append(f"{T['proj'][sp][l]:.0f}{add} / {T['goal'][sp][l]}{sc}{' **LOW**' if bad else ''}")
        out.append(f"| {l} | {yl[l]:.2f} | " + " | ".join(cells) + " |")
    sec_new = {sp: collections.Counter(k for r in rows if r["pool"] == sp for k in r["card"].get("secrets_required", [])) for sp in SPLITS}
    out += ["", "## Secrets", "", "On disk + pending cards requiring the kind + top-up cards requiring it = estimate / target.", "",
            "| Kind | dev | test | test_ood |", "|---|---|---|---|"]
    for k in SECRET_KINDS:
        cells = []
        for sp in SPLITS:
            est = T["sec_have"][sp][k] + T["sec_pend"][sp][k] + sec_new[sp][k]
            if est < T["sec_goal"][sp]:
                low.append(f"secret {k} in {sp}")
            cells.append(f"{T['sec_have'][sp][k]} + {T['sec_pend'][sp][k]} + {sec_new[sp][k]} = {est} / {T['sec_goal'][sp]}")
        out.append(f"| {k} | " + " | ".join(cells) + " |")
    out += ["", "## Cards", ""]
    for sp in SPLITS:
        mine = [r for r in rows if r["pool"] == sp]
        if not mine:
            continue
        k = collections.Counter(sum(l in RARE for l in r["card"]["labels_required"]) for r in mine)
        tb = [r for r in mine if any(l in TIER_B for l in r["card"]["labels_required"])]
        cn = sum(r["card"]["ctx_kw"] == "none" for r in tb)
        out.append(f"- {sp}: rare labels per card {dict(sorted(k.items()))}; `ctx_kw: none` on {cn} of {len(tb)} cards with a "
                   f"tier B label (target {100 * CTX_NONE[sp]:.0f}%); confusables on {sum(bool(r['card'].get('confusables_required')) for r in mine)}; "
                   f"lengths {dict(collections.Counter(r['card']['length'] for r in mine))}")
    ood = [r for r in rows if r["pool"] == "test_ood"]
    out += ["- Extra forms: " + ", ".join(f"{f} {sum(f in r['card']['form_targets'] for r in rows)}" for f in FORM_EXTRA),
            f"- Packs whose TAX_CODE or SOCIAL_INSURANCE is the citizen ID number (dual role): {duals}"]
    if ood:
        out.append("- test_ood cards by held-out value: " + ", ".join(
            f"{a.lstrip('_')}={v} {sum(1 for r in ood if (r['card'].get(a) == v if a != '_form' else v in r['card']['form_targets']))}"
            for a, v in HOLD_ITEMS))
    tech = [r for r in rows if r["card"]["axis_card_id"] in technical]
    if tech:
        ref = lambda v: "UUID" if re.fullmatch(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", v) else \
            "request ID" if v.startswith("req_") else "trace ID" if len(v) == 32 else "commit hash"
        free = collections.Counter(u["split"] for u in us if u["card"]["density"] == "zero")
        free_new = collections.Counter(r["pool"] for r in rows if r["card"]["density"] == "zero")
        size = collections.Counter(u["split"] for u in us) + collections.Counter(r["pool"] for r in rows)
        out += ["", "## Technical look-alikes", "",
                f"{len(tech)} PII-free cards in technical formats, each with three machine-made look-alikes shaped like a regex "
                "label and a machine-made ref_id: " + ", ".join(f"{sp} {sum(r['pool'] == sp for r in tech)}" for sp in SPLITS) + ".", "",
                "- Formats: " + ", ".join(f"{f} {k}" for f, k in collections.Counter(r["card"]["fmt"] for r in tech).most_common()),
                "- Look-alikes: " + ", ".join(f"{TECH_HOW[sh].split(' (')[0].removeprefix('as ')} ({sh}) {k}" for sh, k in
                                              collections.Counter(x for r in tech for x in r["card"]["confusables_required"]).most_common()),
                "- ref_id: " + ", ".join(f"{k} {n}" for k, n in collections.Counter(ref(r["pack"]["ref_id"]) for r in tech).most_common()),
                f"- With a secret: {sum(bool(r['card'].get('secrets_required')) for r in tech)}",
                "- PII-free share after the top-up: " + ", ".join(
                    f"{sp} {free[sp] + free_new[sp]} of {size[sp]} ({100 * (free[sp] + free_new[sp]) / size[sp]:.0f}%)" for sp in SPLITS)]
    new_sc = collections.Counter(r["scenario"]["id"] for r in rows)
    added = sorted(s for s in new_sc if scen[s].get("topup"))
    out += ["", "## Scenarios", "",
            f"- The top-up uses {len(new_sc)} scenarios, {len(added)} of them added for it ({', '.join(added) or 'none'}); "
            f"the most used now has {max(sc_use[s] for s in new_sc)} cards (cap {MAX_USES}); over the cap: "
            f"{[s for s in new_sc if sc_use[s] > MAX_USES] or 'none'}"]
    pii = [r for r in rows if r["persona"]]
    before = {u["persona"] for u in us if u["persona"]}
    other_side = {u["persona"] for u in us if u["persona"] and (u["split"] == "dev")} , {u["persona"] for u in us if u["persona"] and u["split"] != "dev"}
    cross = sum(1 for r in pii if r["persona"]["persona_id"] in other_side[r["pool"] == "dev"])
    out += ["", "## Personas", "",
            f"- {len({r['persona']['persona_id'] for r in pii})} personas, {len({r['persona']['persona_id'] for r in pii} - before)} never used before; "
            f"{cross} cards use a persona already used on the other side"]
    out += ["", "## Batches", ""] + [f"- {sp}: " + ", ".join(f"`{n}`" for n, b in batches if b[0]["pool"] == sp) for sp in SPLITS if nb[sp]]
    if low:
        out += ["", "## Below target", ""] + [f"- {x}" for x in low]
    if notes:
        out += ["", "## Notes", ""] + [f"- {n} ({k} cards)" for n, k in sorted(collections.Counter(notes).items())]
    return "\n".join(out) + "\n", low


def cmd_topup(margin=MARGIN, write=False):
    us = release_units()
    T = topup_need(us, margin)
    scen = all_scenarios(topup=True)
    scs = topup_pools(scen)
    if write:
        return topup_write(T, us, scen, scs, margin)
    rate, fab = T["rate"], MODELS[TOPUP_MODEL]
    out = [f"Release units: {len(us)} cards{' (the top-up plan included)' if (TOPUP / 'assignments.json').exists() else ''}, "
           f"{sum(u['record'] is not None for u in us)} with a record on disk; not yet generated: "
           + ", ".join(f"{m} {sp} {k}" for (m, sp), k in sorted(T["left"].items())) + ".",
           f"Target: the floor times {margin:g}. Pending cards count at their model's yield on its fill records "
           f"(pooled over the rare labels where a label has fewer than {MIN_YIELD_N} cards, marked *).", "",
           "Yield, spans per required label on fill records (cards):"]
    for m in sorted({u["model"] for u in us}):
        if m in REPLACES and not any(u["model"] == m and u["record"] is not None for u in us):
            out.append(f"  {m:17s} no fill records yet; estimated at the yields of {REPLACES[m]}")
            continue
        out.append(f"  {m:17s} " + " ".join(f"{l}={rate[(m, l)][0]:.2f}({abs(rate[(m, l)][1])}{'*' if rate[(m, l)][1] < 0 else ''})"
                                            for l in REGEX))
    out += ["", "Per split and label: on disk + pending estimate = projected / floor, target; short in spans; Fable slots."]
    for sp in SPLITS:
        out.append(f"  {sp}")
        for l in REGEX:
            short = T["goal"][sp][l] - T["proj"][sp][l]
            out.append(f"    {l:17s} {T['have'][sp][l]:4d} + {T['pend'][sp][l]:5.1f} = {T['proj'][sp][l]:5.0f} / {FLOOR[sp][l]:3d}, "
                       f"{T['goal'][sp][l]:3d}" + (f"  short {short:5.1f} -> {T['slots'][sp][l]:3d} slots at {rate[(fab, l)][0]:.2f}"
                                                   if l in T["slots"][sp] else ""))
    use, total = collections.Counter(u["sc"] for u in us), 0
    out += ["", f"Packing estimate: Fable cards, short or medium, at most {RARE_CAP['medium']} regex labels each, on "
                f"scenarios of the split's side with room (cap {MAX_USES} cards per scenario):"]
    for sp in SPLITS:  # test before test_ood: the two share the held scenarios
        cards, unmet = pack(T["slots"][sp], scs[sp], use, sp)
        total += len(cards)
        per = collections.Counter(len(ls) for _, ls in cards)
        scen_of = collections.defaultdict(set)
        for sid, ls in cards:
            for l in ls:
                scen_of[l].add(sid)
        out.append(f"  {sp:8s} {sum(T['slots'][sp].values()):3d} slots -> {len(cards):3d} cards ({per[2]} with two labels, "
                   f"{per[1]} with one), {math.ceil(len(cards) / CAPACITY[TOPUP_MODEL])} batches" + (f"; no room for {unmet}" if unmet else ""))
        for l in T["slots"][sp]:
            room = sum(MAX_USES - use[s["id"]] for s in scs[sp] if not s["pii_free"] and use[s["id"]] < MAX_USES and can_carry(s, l, sp))
            out.append(f"    {l:17s} {T['slots'][sp][l]:3d} slots on {len(scen_of[l]):2d} scenarios; room left {room:4d} cards")
    n_fab = collections.Counter(u["split"] for u in us if u["model"] == fab)
    out += ["", f"Total: {total} Fable cards. Fable records per split now planned: "
            + ", ".join(f"{sp} {n_fab[sp]}" for sp in SPLITS) + f" ({sum(n_fab.values())}).",
            "", "Secrets: on disk + pending required = projected / target (floor times the margin)."]
    for k in SECRET_KINDS:
        out.append(f"  {k:12s} " + "  ".join(
            f"{sp} {T['sec_have'][sp][k]} + {T['sec_pend'][sp][k]} = {T['sec_have'][sp][k] + T['sec_pend'][sp][k]} / {T['sec_goal'][sp]}"
            for sp in SPLITS))
    print("\n".join(out))
    return 0


def topup_write(T, us, scen, scs, margin):
    if TOPUP.exists():
        sys.exit(f"{TOPUP.relative_to(WS)} exists. The top-up plan is written once; `topup` without --write sizes "
                 "what is still short with it counted.")
    assets.CFG["form_extra"] = dict(FORM_EXTRA)
    sc_use = collections.Counter(u["sc"] for u in us)
    seen_specs = {astra_plan.card_spec(c) for p in (SEED, SEED / "astra", DS / "fill") for c in read(p / "cards.json")}
    cards, nds, notes, tried, samplers, sc_use, seen_specs = sample_topup(T, scs, sc_use, seen_specs)
    tech, more_s = sample_tech(scs, sc_use, seen_specs, {sp: len(cards[sp]) for sp in SPLITS})
    technical = frozenset(c["axis_card_id"] for sp in SPLITS for c, *_ in tech[sp])
    for sp in SPLITS:
        cards[sp] += tech[sp]
    samplers += more_s

    bank = assets.read_bank()
    picker = assets.PersonaPicker(bank, random.Random("topup-personas"))
    used = {"dev": set(), "held": set()}
    for u in us:
        if u["persona"]:
            picker.use[u["persona"]] += 1
            used["dev" if u["split"] == "dev" else "held"].add(u["persona"])
    taken, prng = bank_values(bank) | pack_values(DS / "fill" / "packs.json"), random.Random("topup-packs")
    picker.by_split = {"dev": [p for p in bank if p["persona_id"] not in used["held"]]}
    rows, duals = assemble_fill(cards["dev"], picker, "dev", prng, taken, technical)
    used["dev"] |= {r["persona"]["persona_id"] for r in rows if r["persona"]}
    picker.by_split["held"] = [p for p in bank if p["persona_id"] not in used["dev"]]
    more, d2 = assemble_fill(cards["test"] + cards["test_ood"], picker, "held", prng, taken, technical)
    rows, duals = rows + more, duals + d2

    brng, batches = random.Random("topup-batches"), []
    for sp in SPLITS:
        for batch in assets.make_batches([r for r in rows if r["pool"] == sp], brng, capacity=CAPACITY[TOPUP_MODEL]):
            name = f"{TOPUP_MODEL}_topup_{len(batches) + 1:03d}"
            for r in batch:
                r["batch"] = name
            batches.append((name, batch))

    S_all = assets.Sampler(random.Random(0), [], None, len(rows))
    for r in rows:
        S_all.commit(r["card"], r["scenario"])
    S_all.fmt_fallback = sum(S.fmt_fallback for S in samplers)
    report, low = topup_report(T, rows, nds, tried, sc_use, notes, duals, batches, scen, us, margin, technical)
    generic = assets.coverage_report(rows, S_all, [], "Axis coverage of the top-up cards")
    write_plan(TOPUP, batches, brng, report, generic)
    print(f"wrote {len(rows)} cards in {len(batches)} batches to {TOPUP.relative_to(WS)}")
    print("below target: " + (", ".join(low) if low else "nothing"))
    return 1 if low else 0


# ---------------------------------------------------------------- second top-up: look-alikes (Astra)
TOPUP2 = DS / "topup2"
TOPUP2_MODEL = "astra"  # GPT-6.3 Astra at high (SWITCHED)
LOOKALIKE_SHAPES = ("HEALTH_INSURANCE", "TAX_CODE", "LICENSE_PLATE")  # the thinnest look-alikes in test (§12)
LOOKALIKE_GOAL = {"dev": 40, "test": 60}  # look-alikes per shape: 0 false hits in 60 bounds the rate under 5% (95%)
PER_CARD, PER_SHAPE = 3, 2  # look-alikes on a PII-free card, at most PER_SHAPE of one shape
CTX_FREE = {"test": ("CARD_NUMBER", "IP_ADDRESS")}  # labels whose keyword-free share in test is under CTX_FREE_SHARE
CTX_FREE_SHARE, CTX_FREE_SLACK = 0.25, 1.5  # §12; cards for 1.5 times the spans short, as not every value lands bare
CLINIC_HOW = HOW["HEALTH_INSURANCE"][2]  # a medical record code: only on a healthcare card, where it is the hard case
BARE = ", written bare, never as anyone's own identifier"
CODE_NEGS = {"product_code", "ref_id"}  # a PII-free look-alike card's scenario lists one of these, so its codes have a place
FIT_HOW = {  # the roles a look-alike may take; the writer picks the one the situation really has
    "HEALTH_INSURANCE": "as a stock, lot, serial, shipping or record code this situation really holds "
                        "(mã hàng, số lô, số seri, mã vận đơn, mã hồ sơ)",
    "TAX_CODE": "as an order, contract, invoice, receipt, record or application number this situation really holds "
                "(mã đơn hàng, số hợp đồng, mã tra cứu hóa đơn, số biên lai, số hồ sơ)",
    "LICENSE_PLATE": "as a warehouse, shelf, part, SKU, parking bay, locker or ticket code this situation really holds "
                     "(mã kho, mã linh kiện, mã hàng, mã ô đỗ, mã tủ, mã vé)",
}
FIT_NOTE = ("Make the CONFUSABLES codes part of what this message is about, each in a role this situation really has; "
            "do not set them apart as text pasted, attached or sent by mistake, or as lines to ignore.")


def fit_placements(rows, rng):
    """Where the second top-up's look-alikes go. A health-insurance-shaped code on a healthcare card is
    mostly a medical record or lab sample code, the hard case for a keyword rule; every other look-alike
    takes a role its shape allows that the situation really has, which the writer picks (FIT_HOW). Cards
    with look-alikes get FIT_NOTE, and PII-free cards lose the very-brief note, as they hold three. Wave L1
    (astra_topup2_001-007) was planned before this, with a fixed placement drawn for each value; six of its
    19 records set the codes apart as pasted by mistake."""
    for r in rows:
        conf = r["pack"].get("CONFUSABLES", [])
        for c in conf:
            if c["shape"] == "HEALTH_INSURANCE" and r["card"]["domain"] == "healthcare" and rng.random() < 0.6:
                c["how"] = CLINIC_HOW + BARE
            elif c["shape"] in FIT_HOW:
                c["how"] = FIT_HOW[c["shape"]] + BARE
        notes = [n for n in r["pack"].get("notes", [])
                 if not (r["card"]["density"] == "zero" and n.startswith("Keep this message very brief"))]
        notes += [FIT_NOTE] if conf else []
        if notes:
            r["pack"]["notes"] = notes
        else:
            r["pack"].pop("notes", None)


def lookalike_need(us):
    """Look-alikes per split and shape on disk (negatives whose confusable_with names the shape), the
    keyword-free spans of the CTX_FREE labels, and what each split needs: look-alikes per shape to reach
    LOOKALIKE_GOAL, and per CTX_FREE label the spans and ctx_kw: none cards that lift its keyword-free
    share to CTX_FREE_SHARE at GPT-6.3 Astra's yield."""
    N = {"have": {sp: collections.Counter() for sp in SPLITS}, "spans": {sp: collections.Counter() for sp in SPLITS},
         "bare": {sp: collections.Counter() for sp in SPLITS}, "planned": {sp: collections.Counter() for sp in SPLITS}}
    packs2 = read(TOPUP2 / "packs.json") if (TOPUP2 / "packs.json").exists() else {}
    for u in us:
        sp, cid = u["split"], u["card"]["axis_card_id"]
        if u["record"] is None:
            if cid not in packs2:
                sys.exit(f"{cid} ({u['model']}): no record on disk; the second top-up is planned on the finished release")
            N["planned"][sp].update(c["shape"] for c in packs2[cid].get("CONFUSABLES", []))
            continue
        for n in u["record"]["negatives"]:
            N["have"][sp].update(sh for sh in n.get("confusable_with", []) if sh in LOOKALIKE_SHAPES)
        for s in u["record"]["spans"]:
            for l in span_labels(s):
                N["spans"][sp][l] += 1
                N["bare"][sp][l] += s.get("ctx") == "none"
    N["need"] = {sp: {sh: max(0, LOOKALIKE_GOAL.get(sp, 0) - N["have"][sp][sh]) for sh in LOOKALIKE_SHAPES} for sp in SPLITS}
    rate = yields(us)
    N["ctx"] = {}
    for sp, labels in CTX_FREE.items():
        for l in labels:
            have, bare = N["spans"][sp][l], N["bare"][sp][l]
            short = max(0, math.ceil((CTX_FREE_SHARE * have - bare) / (1 - CTX_FREE_SHARE)))
            y = rate[(model_id(TOPUP2_MODEL, f"{TOPUP2_MODEL}_topup2_001"), l)][0]
            N["ctx"][(sp, l)] = {"have": have, "bare": bare, "short": short, "yield": y,
                                 "cards": math.ceil(short * CTX_FREE_SLACK / y) if short else 0}
    return N


def with_confusables(c, shapes):
    """The card with confusables_required set to shapes, placed before its scenario as finish() places it."""
    out = {}
    for k, v in c.items():
        if k == "confusables_required":
            continue
        if k == "scenario" and shapes:
            out["confusables_required"] = list(shapes)
        out[k] = v
    c.clear()
    c.update(out)


def deal_shapes(need, n_cards):
    """PER_CARD shapes for each of n_cards PII-free cards, the most-needed first, at most PER_SHAPE of one
    shape a card. Returns the lists and what stays unmet."""
    rem, out = dict(need), []
    for _ in range(n_cards):
        card = []
        for _ in range(PER_CARD):
            ok = [sh for sh in LOOKALIKE_SHAPES if card.count(sh) < PER_SHAPE]
            pick = max(ok, key=lambda sh: (rem[sh], -LOOKALIKE_SHAPES.index(sh)))
            card.append(pick)
            rem[pick] -= 1
        out.append(sorted(card, key=LOOKALIKE_SHAPES.index))
    return out, {sh: v for sh, v in rem.items() if v > 0}


def sample_topup2(N, scs, sc_use, seen_specs, first=None):
    """Per split: the ctx_kw: none PII cards of CTX_FREE (each requiring its label), then the PII-free cards
    that carry the look-alikes still needed after the PII cards' own. Cards are sampled as in the fill
    (FillSampler, finish), on scenarios of the split's side with room; a PII-free card only on a scenario
    that lists a product code or a reference number (CODE_NEGS), so that its look-alikes have a place.
    Card numbers start at first[split] (1). Updates sc_use and seen_specs."""
    out, samplers, notes = {}, [], []
    pool = dict.fromkeys(LOOKALIKE_SHAPES, 1)
    for sp in SPLITS:
        wants = [l for (s2, l), x in N["ctx"].items() if s2 == sp for _ in range(x["cards"])]
        need = dict(N["need"][sp])
        if not wants and not any(need.values()):
            out[sp] = []
            continue
        nd = Need(sp, {l: 0 for l in REGEX}, {k: 0 for k in SECRET_KINDS}, len(wants), len(wants))
        S = FillSampler(random.Random(f"topup2-{sp}"), scs[sp], sp, len(wants) + sum(need.values()) // PER_CARD + 1,
                        TOPUP2_MODEL, nd, sc_use)
        S.lengths = TOPUP_LENGTHS
        got = []
        for label in wants:
            cands = candidates(S, False, None, label)
            if not cands:
                sys.exit(f"{sp}: no PII scenario with room can require {label}")
            S.pii, S.must_secret = True, None
            S.fmt_allow = {f for s in cands for f in fmts_for(s, label, None)}
            for _ in range(120):
                c = S.card({"_label": label, "ctx_kw": "none"})
                if c and finish(S, nd, S.rng, c[0], c[1], None, label, seen_specs, shape_pool=pool):
                    break
            else:
                sys.exit(f"{sp}: no ctx_kw none card could be sampled for {label}")
            commit(S, nd, c[0], c[1], None, collections.Counter())
            for sh in c[0].get("confusables_required", []):
                need[sh] = need.get(sh, 0) - 1
            got.append(c)
        need = {sh: max(0, v) for sh, v in need.items()}
        n_free = math.ceil(sum(need.values()) / PER_CARD)
        shapes, unmet = deal_shapes(need, n_free)
        if unmet:
            notes.append(f"{sp}: look-alikes left unmet {unmet}")
        S.pii, S.must_secret, S.fmt_allow = False, None, None
        S.scs = [s for s in S.scs if not s["pii_free"] or CODE_NEGS & set(s["negatives"])]
        for sh in shapes:
            for _ in range(120):
                c = S.card({"density": "zero"})
                if c and finish(S, nd, S.rng, c[0], c[1], None, None, seen_specs, shape_pool=pool, n_shapes=0):
                    break
            else:
                sys.exit(f"{sp}: no PII-free card could be sampled")
            with_confusables(c[0], sh)
            commit(S, nd, c[0], c[1], None, collections.Counter())
            got.append(c)
        samplers.append(S)
        out[sp] = [({"axis_card_id": f"ac-topup2-{ID_TAG[sp]}-{i:06d}", **c}, sc, TOPUP2_MODEL, sp)
                   for i, (c, sc) in enumerate(got, (first or {}).get(sp, 1))]
    return out, samplers, notes


def topup2_report(N, rows, batches, us, sc_use, notes):
    new = {sp: collections.Counter() for sp in SPLITS}
    for r in rows:
        new[r["pool"]].update(c["shape"] for c in r["pack"].get("CONFUSABLES", []))
    size = collections.Counter(u["split"] for u in us)
    n_sp = collections.Counter(r["pool"] for r in rows)
    nb = collections.Counter(b[0]["pool"] for _, b in batches)
    out = ["# Second top-up: look-alikes", "",
           f"{len(rows)} GPT-6.3 Astra cards on top of the {len(us)} release records, for precision on look-alikes "
           "(GENERATION_GUIDELINE.md §12) and the keyword-free share of two test labels. Written by "
           "`dataset/tools/fill_plan.py topup2 --write`.", "", "## Cards per split", "",
           "| Split | Cards | Batches | Split after the top-up |", "|---|---:|---:|---:|"]
    for sp in SPLITS:
        if n_sp[sp]:
            out.append(f"| {sp} | {n_sp[sp]} | {nb[sp]} | {size[sp]} + {n_sp[sp]} = {size[sp] + n_sp[sp]} |")
    out.append(f"| total | {len(rows)} | {len(batches)} | {len(us)} + {len(rows)} = {len(us) + len(rows)} |")
    out += ["", "## Look-alikes", "",
            f"Negatives whose `confusable_with` names the shape: on disk + planned = after / goal. A planned look-alike is a "
            f"CONFUSABLES value, written exactly as given; the goal is {LOOKALIKE_GOAL}.", "",
            "| Shape | " + " | ".join(SPLITS) + " |", "|---|---|---|---|"]
    for sh in LOOKALIKE_SHAPES:
        out.append(f"| {sh} | " + " | ".join(
            f"{N['have'][sp][sh]} + {new[sp][sh]} = {N['have'][sp][sh] + new[sp][sh]}" + (f" / {LOOKALIKE_GOAL[sp]}" if sp in LOOKALIKE_GOAL else "")
            for sp in SPLITS) + " |")
    out += ["", "## Keyword-free values", "",
            f"Disclosed person-owned spans with `ctx: none`, on disk; spans short of {100 * CTX_FREE_SHARE:.0f}%; "
            f"`ctx_kw: none` cards planned for {CTX_FREE_SLACK:g} times that at GPT-6.3 Astra's yield.", "",
            "| Split | Label | Spans | Keyword-free | Share | Short | Yield | Cards |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    for (sp, l), x in N["ctx"].items():
        out.append(f"| {sp} | {l} | {x['have']} | {x['bare']} | {100 * x['bare'] / max(1, x['have']):.0f}% | {x['short']} | "
                   f"{x['yield']:.2f} | {x['cards']} |")
    out += ["", "## Cards", ""]
    for sp in SPLITS:
        mine = [r for r in rows if r["pool"] == sp]
        if mine:
            free = [r for r in mine if r["card"]["density"] == "zero"]
            out.append(f"- {sp}: {len(mine) - len(free)} PII cards (`ctx_kw: none`), {len(free)} PII-free; formats "
                       + ", ".join(f"{f} {k}" for f, k in collections.Counter(r["card"]["fmt"] for r in mine).most_common())
                       + f"; with a secret {sum(bool(r['card'].get('secrets_required')) for r in mine)}")
    placed = collections.Counter(c["how"].split(" (")[0].removeprefix("as ") for r in rows for c in r["pack"].get("CONFUSABLES", []))
    out += ["- Look-alike placements: " + ", ".join(f"{h} {k}" for h, k in placed.most_common())]
    used = collections.Counter(r["scenario"]["id"] for r in rows)
    out += [f"- Scenarios: {len(used)}; the most used now has {max(sc_use[s] for s in used)} cards (cap {MAX_USES})"]
    free_before = collections.Counter(u["split"] for u in us if u["card"]["density"] == "zero")
    free_new = collections.Counter(r["pool"] for r in rows if r["card"]["density"] == "zero")
    out += ["- PII-free share after the top-up: " + ", ".join(
        f"{sp} {free_before[sp] + free_new[sp]} of {size[sp] + n_sp[sp]} ({100 * (free_before[sp] + free_new[sp]) / (size[sp] + n_sp[sp]):.0f}%)"
        for sp in SPLITS if n_sp[sp])]
    out += ["", "## Batches", ""] + [f"- {sp}: " + ", ".join(f"`{n}`" for n, b in batches if b[0]["pool"] == sp) for sp in SPLITS if nb[sp]]
    if notes:
        out += ["", "## Notes", ""] + [f"- {n}" for n in notes]
    return "\n".join(out) + "\n"


def kept_topup2(us):
    """For --replan: the second top-up's batches whose records are all on disk, in plan order, and the
    assignments of their cards. Stops on a batch that is only partly on disk."""
    done = {u["card"]["axis_card_id"] for u in us if u["record"] is not None}
    a = read(TOPUP2 / "assignments.json")
    order = list(dict.fromkeys(x["batch"] for x in a))
    kept = [b for b in order if all(x["axis_card_id"] in done for x in a if x["batch"] == b)]
    partial = [b for b in order if b not in kept and any(x["axis_card_id"] in done for x in a if x["batch"] == b)]
    if partial:
        sys.exit(f"partly on disk: {', '.join(partial)}; finish or drop those records before a replan")
    if kept != order[:len(kept)]:
        sys.exit(f"the kept batches {', '.join(kept)} are not the first of the plan")
    return kept, [x for x in a if x["batch"] in kept]


def cmd_topup2(write=False, replan=False):
    us = release_units()
    if replan and not TOPUP2.exists():
        sys.exit(f"{TOPUP2.relative_to(WS)} does not exist; plan it with --write")
    kept, kept_a = kept_topup2(us) if replan else ([], [])
    if replan:  # the cards not yet generated are planned again
        us = [u for u in us if not (u["card"]["axis_card_id"].startswith("ac-topup2-") and u["record"] is None)]
    N = lookalike_need(us)
    if not write and not replan:
        print(f"Release units: {len(us)} records. Look-alikes per shape on disk (goal {LOOKALIKE_GOAL}):")
        for sp in SPLITS:
            print(f"  {sp:8s} " + "  ".join(f"{sh} {N['have'][sp][sh]} (need {N['need'][sp][sh]}"
                                             + (f", planned in {TOPUP2.name} {N['planned'][sp][sh]}" if TOPUP2.exists() else "") + ")"
                                             for sh in LOOKALIKE_SHAPES))
        print(f"Keyword-free share (goal {100 * CTX_FREE_SHARE:.0f}%):")
        for (sp, l), x in N["ctx"].items():
            print(f"  {sp:8s} {l:12s} {x['bare']}/{x['have']} = {100 * x['bare'] / max(1, x['have']):.1f}%; short {x['short']} spans "
                  f"-> {x['cards']} ctx_kw none cards at {x['yield']:.2f}")
        total = sum(x["cards"] for x in N["ctx"].values()) + sum(math.ceil(sum(N["need"][sp].values()) / PER_CARD) for sp in SPLITS)
        print(f"About {total} cards in {math.ceil(total / CAPACITY[TOPUP2_MODEL])} batches of {CAPACITY[TOPUP2_MODEL]} "
              f"(fewer PII-free cards when the PII cards bring look-alikes of their own).")
        return 0
    if TOPUP2.exists() and not replan:
        sys.exit(f"{TOPUP2.relative_to(WS)} exists. The second top-up plan is written once; --replan plans the cards not yet generated again.")
    old = TOPUP2.with_name(TOPUP2.name + ".old")
    if replan and old.exists():
        sys.exit(f"{old.relative_to(WS)} exists; remove it before another replan")
    assets.CFG["form_extra"] = dict(FORM_EXTRA)
    scen = all_scenarios(topup=True)
    scs = topup_pools(scen)
    sc_use = collections.Counter(u["sc"] for u in us)
    plans = (SEED, SEED / "astra", DS / "fill", TOPUP)
    seen_specs = {astra_plan.card_spec(c) for p in plans for c in read(p / "cards.json")}
    kept_ids = {x["axis_card_id"] for x in kept_a}
    old_cards = read(TOPUP2 / "cards.json") if replan else []
    seen_specs |= {astra_plan.card_spec(c) for c in old_cards if c["axis_card_id"] in kept_ids}
    first = {sp: 1 + sum(x["pool"] == sp for x in kept_a) for sp in SPLITS}
    cards, samplers, notes = sample_topup2(N, scs, sc_use, seen_specs, first)

    bank = assets.read_bank()
    picker = assets.PersonaPicker(bank, random.Random("topup2-personas"))
    used = {"dev": set(), "held": set()}
    for u in us:
        if u["persona"]:
            picker.use[u["persona"]] += 1
            used["dev" if u["split"] == "dev" else "held"].add(u["persona"])
    taken = bank_values(bank) | pack_values(DS / "fill" / "packs.json") | pack_values(TOPUP / "packs.json")
    if replan:
        taken |= pack_values(TOPUP2 / "packs.json")
    prng = random.Random("topup2-packs")
    picker.by_split = {"dev": [p for p in bank if p["persona_id"] not in used["held"]],
                       "held": [p for p in bank if p["persona_id"] not in used["dev"]]}
    rows, _ = assemble_fill(cards["dev"], picker, "dev", prng, taken)
    more, _ = assemble_fill(cards["test"] + cards["test_ood"], picker, "held", prng, taken)
    rows += more
    fit_placements(rows, random.Random("topup2-how"))

    brng, batches = random.Random("topup2-batches"), []
    for sp in SPLITS:
        for batch in assets.make_batches([r for r in rows if r["pool"] == sp], brng, capacity=CAPACITY[TOPUP2_MODEL]):
            name = f"{TOPUP2_MODEL}_topup2_{len(kept) + len(batches) + 1:03d}"
            for r in batch:
                r["batch"] = name
            batches.append((name, batch))
    S_all = assets.Sampler(random.Random(0), [], None, len(rows))
    for r in rows:
        S_all.commit(r["card"], r["scenario"])
    S_all.fmt_fallback = sum(S.fmt_fallback for S in samplers)
    if replan:
        notes = [f"Replanned: {len(kept_a)} cards in {len(kept)} batches already on disk are kept as they were "
                 f"({kept[0]}–{kept[-1]}); the counts above are what this plan adds to them."] + notes if kept else notes
    report = topup2_report(N, rows, batches, us, sc_use, notes)
    generic = assets.coverage_report(rows, S_all, [], "Axis coverage of the second top-up cards")
    if not replan:
        write_plan(TOPUP2, batches, brng, report, generic)
        print(f"wrote {len(rows)} cards in {len(batches)} batches to {TOPUP2.relative_to(WS)}")
        return 0
    new = TOPUP2.with_name(TOPUP2.name + ".new")
    if new.exists():
        shutil.rmtree(new)
    write_plan(new, batches, brng, report, generic)
    old_personas = {p["persona_id"]: p for p in read(TOPUP2 / "personas.json")}
    kept_personas = [old_personas[x["persona_id"]] for x in kept_a if x["persona_id"]]
    merged = {
        "cards.json": [c for c in old_cards if c["axis_card_id"] in kept_ids] + read(new / "cards.json"),
        "packs.json": {**{k: v for k, v in read(TOPUP2 / "packs.json").items() if k in kept_ids}, **read(new / "packs.json")},
        "personas.json": list({p["persona_id"]: p for p in kept_personas + read(new / "personas.json")}.values()),
        "assignments.json": kept_a + read(new / "assignments.json"),
    }
    for name, obj in merged.items():
        (new / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for b in kept:
        shutil.copy2(TOPUP2 / "batches" / f"{b}.txt", new / "batches" / f"{b}.txt")
    TOPUP2.rename(old)
    new.rename(TOPUP2)
    print(f"kept {len(kept_a)} cards in {len(kept)} batches; planned {len(rows)} cards in {len(batches)} batches "
          f"({batches[0][0] if batches else '-'}–{batches[-1][0] if batches else '-'}); old plan in {old.relative_to(WS)}")
    return 0


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "partition" and len(argv) == 2:
        sys.exit(cmd_partition())
    if cmd == "plan" and len(argv) == 3:
        sys.exit(cmd_plan(argv[2]))
    opts = argv[2:]
    if cmd == "topup" and all(a == "--write" or a.startswith("--margin=") for a in opts):
        margin = next((float(a.split("=", 1)[1]) for a in opts if a.startswith("--margin=")), MARGIN)
        sys.exit(cmd_topup(margin, "--write" in opts))
    if cmd == "topup2" and all(a in ("--write", "--replan") for a in opts) and len(opts) <= 1:
        sys.exit(cmd_topup2("--write" in opts, "--replan" in opts))
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
