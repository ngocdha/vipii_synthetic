#!/usr/bin/env python3
"""Stage 1b: the fill plan that takes release v0.1 to 2,000 records (GENERATION_GUIDELINE.md §2, §7, §9).

    python3 dataset/tools/fill_plan.py partition
    python3 dataset/tools/fill_plan.py plan dataset/fill

partition  Splits the generated records and the kept Seed A and B cards by scenario, then prints, per
           regex label, secret kind and side, what those records hold, what the floors still need, and
           how much room the scenarios have left. Writes nothing.
plan OUT   Writes the fill plan to OUT, which must not exist yet: partition.json, cards.json,
           packs.json, personas.json, assignments.json, batches/ and coverage_report.md.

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


def all_scenarios():
    """Every scenario by id, with the overlay applied and `secrets` set (empty when none). `base_labels`
    keeps the labels a scenario had before the overlay."""
    fill, overlay = load_fill_scenarios()
    out = {}
    for s in assets.load_scenarios() + fill:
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
              "PASSPORT": "product_code", "LICENSE_PLATE": "product_code", "DATE_OF_BIRTH": "non_dob_date"}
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


def finish(S, nd, rng, c, sc, secret, label, seen_specs):
    """Fill-only parts of a card: the rare-label cap, secrets, ctx_kw none and confusables. False if the
    card has to be sampled again."""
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
    n = 2 if c["density"] == "zero" else int(rng.random() < CONFUSABLE_SHARE)
    pool = dict(SHAPES)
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


def sample_split(split, cells, nd, scs, sc_use, seen_specs, notes, attempt=0):
    """The split's new cards, the models interleaved so that each gets its share of the rare labels."""
    tag = f"-{attempt}" if attempt else ""
    samplers = {m: FillSampler(random.Random(f"fill-{m}-{split}{tag}"), scs, split, cells[m], m, nd, sc_use) for m in cells}
    zeros = {m: round(PII_FREE * cells[m]) for m in cells}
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


def fill_blocks(pack, card, rng, taken, notes):
    """The SECRETS and CONFUSABLES blocks the card asks for."""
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
        pack["CONFUSABLES"] = [gen_confusable(s, card, rng, taken) for s in card["confusables_required"]]
    if card["density"] == "zero" and ("SECRETS" in pack or "CONFUSABLES" in pack):
        notes.append("Write the SECRETS and CONFUSABLES values exactly as given; the other look-alikes may be restyled.")


def assemble_fill(cards, picker, side, rng, taken):
    """Persona, other people and pack for each card, as assets.assemble does, plus the fill blocks."""
    rows, duals = [], 0
    for c, sc, model, split in cards:
        if c["density"] == "zero":
            pack = assets.lookalike_pack(c, rng)
            notes = []
            if c.get("disclosed_example"):
                notes.append("Include 1-2 format-example or sample-data PII-shaped values tagged disclosed: false (no disclosed PII).")
            elif c["length"] == "short" and c["fmt"] in ("chat_turn", "sms_zalo") and rng.random() < assets.CFG.get("ultra_short_share", 0):
                notes.append("Keep this message very brief (10-25 words), like a real quick chat or SMS.")
            fill_blocks(pack, c, rng, taken, notes)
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

    out.mkdir(parents=True)
    (out / "batches").mkdir()
    dump = lambda name, obj: (out / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for name, batch in batches:
        text = "Write one record per item below, in order.\n\n" + assets.spare_values(brng) + "\n\n" + \
               "\n".join(assets.item_text(r["card"], r["persona"], r["pack"]) for r in batch)
        (out / "batches" / f"{name}.txt").write_text(text, encoding="utf-8")
    order = [r for _, b in batches for r in b]
    dump("partition.json", P.to_json())
    dump("cards.json", [r["card"] for r in order])
    dump("packs.json", {r["card"]["axis_card_id"]: r["pack"] for r in order})
    personas = {}
    for r in order:
        if r["persona"]:
            personas[r["persona"]["persona_id"]] = {k: v for k, v in r["persona"].items() if k not in ("values", "org", "split")}
    dump("personas.json", list(personas.values()))
    dump("assignments.json", [{"axis_card_id": r["card"]["axis_card_id"], "scenario_id": r["scenario"]["id"],
                               "persona_id": r["persona"]["persona_id"] if r["persona"] else None, "pool": r["pool"],
                               "model": MODELS[r["model"]], "batch": r["batch"]} for r in order])
    (out / "coverage_report.md").write_text(report + "\n" + generic.replace("# Axis coverage", "## Axis coverage", 1)
                                            .replace("\n## ", "\n### "), encoding="utf-8")
    print(f"wrote {len(order)} cards in {len(batches)} batches to {out}")
    print("below target: " + (", ".join(low) if low else "nothing"))
    return 1 if low else 0


def cmd_partition():
    print(Partition(units(), all_scenarios()).report())
    return 0


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "partition" and len(argv) == 2:
        sys.exit(cmd_partition())
    if cmd == "plan" and len(argv) == 3:
        sys.exit(cmd_plan(argv[2]))
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
