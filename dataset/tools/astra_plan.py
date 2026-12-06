"""Prepare the Astra seed batches in a new directory using the frozen A/B inputs."""
import json
import random
import sys
from pathlib import Path

import assets


SPLITS = [("train", "exemplar", 375), ("test", "seed_test", 60), ("test_ood", "seed_test_ood", 65)]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def card_spec(card):
    return json.dumps({k: v for k, v in card.items() if k != "axis_card_id"}, sort_keys=True)


def prepare(out):
    seed = assets.ROOT / "seed"
    seen_ids = {row["axis_card_id"] for row in read(seed / "assignments.json")}
    seen_specs = {card_spec(card) for card in read(seed / "cards.json")}
    bank = assets.read_bank()
    scenarios = assets.load_scenarios()
    by_persona = {p["persona_id"]: p for p in bank}
    by_scenario = {s["id"]: s for s in scenarios}
    pilot = []
    for item in read(seed / "astra_pilot.json"):
        pilot.append({
            "card": item["card"], "scenario": by_scenario[item["scenario_id"]],
            "persona": by_persona[item["persona_id"]] if item["persona_id"] else None,
            "pack": item["pack"], "pool": "exemplar",
            "others": [(rel, by_persona[pid], linked) for rel, pid, linked in item["others"]],
        })
        seen_specs.add(card_spec(item["card"]))
    pilot_ids = {r["card"]["axis_card_id"] for r in pilot}
    splits = []
    for split, pool, count in SPLITS:
        rng = random.Random(f"62-{split}")
        completed = pilot if split == "train" else []
        prefix = f"ac-astra-{split.replace('_', '')}"
        remaining = count - len(completed)
        cards, sampler, notes = assets.sample_cards(remaining, split, rng, scenarios, prefix)
        if len(cards) != remaining:
            raise ValueError(f"{split} sampled {len(cards)} cards, expected {remaining}")
        # The eight completed card IDs are interleaved with the pending IDs in train.
        ids = (f"{prefix}-{i:06d}" for i in range(1, count + 1))
        fresh_ids = (cid for cid in ids if cid not in pilot_ids)
        for card, _ in cards:
            card["axis_card_id"] = next(fresh_ids)
            if card_spec(card) in seen_specs:
                # Distinguish an otherwise repeated specification using a compatible
                # identifier cue, favouring the least represented cue in this split.
                counts = sampler.count["ctx_kw"]
                for cue in sorted(assets.CFG["marginals"]["ctx_kw"], key=counts.__getitem__):
                    variant = {**card, "ctx_kw": cue}
                    if assets.compatible(variant) and card_spec(variant) not in seen_specs:
                        counts[card["ctx_kw"]] -= 1
                        counts[cue] += 1
                        card["ctx_kw"] = cue
                        break
                else:
                    raise ValueError(f"Repeated card specification for {card['axis_card_id']}")
            seen_specs.add(card_spec(card))
        for row in completed:
            sampler.commit(row["card"], row["scenario"])
            sampler.fmt_fallback += row["card"]["fmt"] not in row["scenario"]["fmts"]
        rows = completed + assets.assemble(cards, bank, rng, lambda card: pool)
        for row in rows:
            card = row["card"]
            cid = card["axis_card_id"]
            if cid in seen_ids or assets.uses_holdout(card) != (split == "test_ood"):
                raise ValueError(f"Duplicate card ID or holdout mismatch for {cid}")
            seen_ids.add(cid)
            people = [q for _, q, _ in row.get("others", [])]
            if row["persona"]:
                people.append(row["persona"])
            if any(p["split"] != split for p in people):
                raise ValueError(f"Cross-split person in {cid}")
        splits.append((split, rows, sampler, notes))

    # Keep each request within one pool and one length regime, including the last partial batch.
    out.mkdir(parents=True, exist_ok=False)
    (out / "batches").mkdir()
    rng = random.Random(62)
    batch_of = {}
    batches = [pilot]
    weights = assets.CFG["batching"]["weight"]
    for lengths, capacity in [(("short", "medium"), 3), (("long",), weights["long"]), (("xlong",), weights["xlong"])]:
        for _, rows, _, _ in splits:
            group = [r for r in rows if r["card"]["length"] in lengths and r["card"]["axis_card_id"] not in pilot_ids]
            batches.extend(assets.make_batches(group, rng, capacity=capacity))
    for batch in batches:
        name = f"astra_{len(batch_of) + 1:03d}"
        batch_of[name] = [r["card"]["axis_card_id"] for r in batch]
        message = "Write one record per item below, in order.\n\n" + assets.spare_values(rng) + "\n\n"
        for row in batch:
            row.update(batch=name, model="gpt-6.2-astra")
        message += "\n".join(assets.item_text(r["card"], r["persona"], r["pack"]) for r in batch)
        (out / "batches" / f"{name}.txt").write_text(message, encoding="utf-8")

    cards, packs, personas, assignments = {}, {}, {}, {}
    for split, rows, sampler, notes in splits:
        folder = out / split
        assets.write_plan(rows, folder, sampler, notes, f"Astra seed coverage for {split}")
        cards.update((c["axis_card_id"], c) for c in read(folder / "cards.json"))
        packs.update(read(folder / "packs.json"))
        personas.update((p["persona_id"], p) for p in read(folder / "personas.json"))
        assignments.update((a["axis_card_id"], a) for a in read(folder / "assignments.json"))
    order = [cid for ids in batch_of.values() for cid in ids]
    if len(order) != 500 or set(order) != cards.keys() or cards.keys() != packs.keys() or cards.keys() != assignments.keys():
        raise ValueError("Astra batches, cards, packs and assignments must cover the same 500 unique cards")
    write(out / "cards.json", [cards[cid] for cid in order])
    write(out / "packs.json", {cid: packs[cid] for cid in order})
    write(out / "personas.json", list(personas.values()))
    write(out / "assignments.json", [assignments[cid] for cid in order])
    print(f"Wrote {len(order)} cards in {len(batch_of)} batches to {out}")


if __name__ == "__main__":
    prepare(Path(sys.argv[1]))
