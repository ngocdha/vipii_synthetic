#!/usr/bin/env python3
"""Reference tooling for the synthetic Vietnamese PII dataset.

Commands
  build-prompts                      render prompts/*.md into prompts/rendered/*.txt
  convert GEN.json CARDS.json OUT [--stage= --model= --effort= --prompt_version= --packs=PACKS.json
                                   --assignments=ASSIGNMENTS.json --prompt_versions=VERSIONS.json]
                                     model output (tagged text) + cards -> stored records (JSONL);
                                     PACKS.json maps axis_card_id to its value pack (seed and bulk stages);
                                     ASSIGNMENTS.json gives each card's batch for provenance.batch_id;
                                     VERSIONS.json gives the prompt version per batch (needs ASSIGNMENTS.json;
                                     --prompt_version overrides it; without either the version is v1)
  validate RECORDS.jsonl [PERSONAS.json] [--packs=PACKS.json]
                                     run the deterministic validators, print a report
  gen-values [N] [--seed=S]          print N valid tax codes (personal, company) and card numbers,
                                     as the paragraph to paste into a seed-stage user message
  selftest                           convert + validate examples/worked_examples.*; exit 1 on any fatal

Standard library only. `jsonschema` is used for V01 when it is installed (with a stdlib fallback).
Validators implemented here: V01-V08, V10-V13, V15-V23 and the card checks (C01-C07).
Tagged text carries PII as ⟦LABEL|…⟧, look-alikes as ⟦NEG:kind|…⟧ and, from prompt v3, credentials and
one-time codes as ⟦SECRET:kind|…⟧. ⟦NEG:otp|…⟧, the tag of prompts v1 and v2, is read as ⟦SECRET:otp|…⟧.
Not implemented (need corpus state or external resources): V09 blocklist, V14 near-duplicates.
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import ipaddress
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORMATS = json.loads((ROOT / "schema" / "formats.json").read_text(encoding="utf-8"))
PROVINCES = set(FORMATS["cccd_province_codes"])
PREFIX_TO_CARRIER = {p: c for c, ps in FORMATS["mobile_prefixes"].items() for p in ps}
LABEL_RE = {k: re.compile(v) for k, v in FORMATS["label_regex"].items()}
NOT_PHONE_RE = re.compile(FORMATS["not_personal_phone"]["regex"])
SAMPLE_VALUES = set(FORMATS["sample_values"])
TODAY = dt.date.today()
SECRET_RE = {k: re.compile(v) for k, v in FORMATS["secret_formats"].items() if not k.startswith("_") and isinstance(v, str)}
SECRET_KINDS = set(SECRET_RE)
DENIED_KEY_PREFIXES = tuple(FORMATS["secret_formats"]["denied_api_key_prefixes"])
NEG_AS_SECRET = {"otp"}  # ⟦NEG:otp|…⟧ from prompts v1 and v2 is a secret, not a look-alike


def _keyword_res(words):
    """Two regexes: words without diacritics, for the folded text; words with them, for the text as written."""
    def build(ws, edge):
        ws = sorted(set(ws), key=len, reverse=True)
        return re.compile(rf"(?<!{edge})(?:" + "|".join(map(re.escape, ws)) + rf")(?!{edge})") if ws else None
    plain = [w for w in words if not re.search(r"[^\x00-\x7f]", w)]
    return build(plain, "[a-z0-9]"), build([w for w in words if w not in plain], r"\w")


CTX_WINDOW = FORMATS["ctx_keywords"]["window"]
CTX_KW = {label: {level: _keyword_res(kw.get(level, [])) for level in ("strong", "weak")}
          for label, kw in FORMATS["ctx_keywords"].items() if label.isupper()}

STRUCTURED = {
    "NATIONAL_ID", "OLD_NATIONAL_ID", "PASSPORT", "TAX_CODE", "PHONE", "EMAIL", "BANK_ACCOUNT",
    "CARD_NUMBER", "LICENSE_PLATE", "SOCIAL_INSURANCE", "HEALTH_INSURANCE", "DRIVER_LICENSE",
    "IP_ADDRESS", "DEVICE_ID", "DATE_OF_BIRTH", "OTHER_ID",
}
DIGIT_LABELS = {"NATIONAL_ID", "OLD_NATIONAL_ID", "TAX_CODE", "BANK_ACCOUNT", "CARD_NUMBER",
                "SOCIAL_INSURANCE", "DRIVER_LICENSE"}
TIER = {  # Decree 356/2025/ND-CP: Article 3 = basic, Article 4 = sensitive. See taxonomy.md.
    **{l: "basic" for l in ["NATIONAL_ID", "OLD_NATIONAL_ID", "PASSPORT", "TAX_CODE", "PHONE", "EMAIL",
                             "LICENSE_PLATE", "SOCIAL_INSURANCE", "HEALTH_INSURANCE", "DRIVER_LICENSE",
                             "IP_ADDRESS", "DEVICE_ID", "DATE_OF_BIRTH", "OTHER_ID", "PERSON", "ADDRESS",
                             "USERNAME", "AGE", "GENDER", "NATIONALITY", "MARITAL_STATUS"]},
    **{l: "sensitive" for l in ["BANK_ACCOUNT", "CARD_NUMBER", "ETHNICITY", "RELIGION", "POLITICAL_VIEW",
                                 "HEALTH", "SEXUAL_ORIENTATION", "CRIMINAL_RECORD", "FINANCIAL_INFO",
                                 "LOCATION", "BIOMETRIC"]},
    "ORGANIZATION": "quasi", "JOB_TITLE": "quasi",
}
LABELS = set(TIER)
VIET_TEXT_LABELS = {"PERSON", "ADDRESS", "ORGANIZATION", "LOCATION"}  # spans written in Vietnamese words

OPEN, CLOSE = "⟦", "⟧"  # ⟦ ⟧
TAG_RE = re.compile(
    OPEN + r"(?:(NEG|SECRET):([a-z_]+)|([A-Z_]+)((?:\+[A-Z_]+)*))(?:#([A-Za-z0-9_-]+))?\|([^" + OPEN + CLOSE + r"]*)" + CLOSE)


# ---------------------------------------------------------------- helpers
def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def fold(s: str) -> str:
    """Lowercase and strip Vietnamese diacritics (đ -> d)."""
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return "".join(c for c in s if not unicodedata.combining(c))


def digits(s: str) -> str:
    return re.sub(r"\D", "", s)


def has_diacritics(s: str) -> bool:
    return fold(s) != s.lower()


def mst_ok(d: str) -> bool:
    if len(d) not in (10, 13) or not d.isdigit() or d[2:9] == "0000000":
        return False
    if len(d) == 13 and d[10:] == "000":
        return False
    check = 10 - sum(w * int(c) for w, c in zip(FORMATS["mst_weights"], d[:9])) % 11
    return check < 10 and int(d[9]) == check


def luhn_ok(d: str) -> bool:
    total = 0
    for i, c in enumerate(reversed(d)):
        n = int(c)
        if i % 2 == 1:
            n = n * 2 - 9 if n > 4 else n * 2
        total += n
    return total % 10 == 0


def norm_phone(s: str) -> str | None:
    d = digits(s)
    if d.startswith("84") and len(d) in (11, 12):
        d = "0" + d[2:]
    if s.strip().startswith("+84") and not d.startswith("0"):
        d = "0" + d
    if len(d) == 10 and d[:3] in PREFIX_TO_CARRIER:
        return "+84" + d[1:]
    if re.match(FORMATS["landline"]["national_regex"], d):
        return "+84" + d[1:]
    return None


EN_MONTHS = {m: i for i, m in enumerate(
    ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}
EN_MONTH = (r"jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|"
            r"sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?")


def norm_dob(s: str) -> str | None:
    f = fold(s)
    iso = re.search(r"((?:19|20)\d{2})[/\-.](\d{1,2})[/\-.](\d{1,2})", f)  # 1989-03-17, as in JSON and logs
    if iso:
        try:
            return dt.date(int(iso.group(1)), int(iso.group(2)), int(iso.group(3))).isoformat()
        except ValueError:
            return None
    m = re.search(r"(\d{1,2})\s*[/\-.]\s*(\d{1,2})\s*[/\-.]\s*(\d{2,4})", f) or \
        re.search(r"(\d{1,2})\s*thang\s*(\d{1,2})\s*(?:nam)?\s*(\d{4})", f)
    if m:
        d, mth, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if y < 100:
            y += 2000 if y <= TODAY.year % 100 else 1900
        try:
            return dt.date(y, mth, d).isoformat()
        except ValueError:
            return None
    # A month written as an English word: "9 February 1996", "9th Feb 1996", "February 9, 1996".
    en = re.search(rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s*(?:of\s+)?({EN_MONTH})\b\.?,?\s*((?:19|20)\d{{2}})\b", f)
    if en:
        d, mth, y = en.group(1), en.group(2), en.group(3)
    else:
        en = re.search(rf"\b({EN_MONTH})\b\.?\s*(\d{{1,2}})(?:st|nd|rd|th)?,?\s*((?:19|20)\d{{2}})\b", f)
        if en:
            mth, d, y = en.group(1), en.group(2), en.group(3)
    if en:
        try:
            return dt.date(int(y), EN_MONTHS[mth[:3]], int(d)).isoformat()
        except ValueError:
            return None
    m = re.fullmatch(r"\D*((?:19|20)\d{2})\D*", f)
    return m.group(1) if m else None


def auto_normalize(label: str, text: str) -> str | None:
    """Canonical value for a complete-form span, or None when it cannot be derived."""
    if label == "PHONE":
        return norm_phone(text)
    if label == "DATE_OF_BIRTH":
        return norm_dob(text)
    if label in DIGIT_LABELS:
        return digits(text) or None
    if label in ("PASSPORT", "HEALTH_INSURANCE", "LICENSE_PLATE"):
        return re.sub(r"[^A-Z0-9]", "", text.upper()) or None
    if label == "EMAIL":
        return text.lower()
    if label == "IP_ADDRESS":
        return text
    return None


def persona_mismatch(label: str, norm: str, persona: dict) -> str | None:
    """Disagreement between a value and the record's persona (other people may appear, so only a warning)."""
    if label == "NATIONAL_ID" and re.fullmatch(r"\d{12}", norm):
        c, year = int(norm[3]), (1900 if int(norm[3]) < 2 else 2000) + int(norm[4:6])
        if persona.get("birth_year") and persona["birth_year"] != year:
            return f"citizen ID birth year {year} != persona {persona['birth_year']}"
        if persona.get("gender") in ("male", "female") and (c % 2 == 1) != (persona["gender"] == "female"):
            return "citizen ID gender digit disagrees with persona"
        if persona.get("birth_province_code") and persona["birth_province_code"] != norm[:3]:
            return f"citizen ID province {norm[:3]} != persona {persona['birth_province_code']}"
    if label == "DATE_OF_BIRTH" and persona.get("birth_year") and int(norm[:4]) != persona["birth_year"]:
        return f"birth year {norm[:4]} != persona {persona['birth_year']}"
    return None


def value_error(label: str, norm: str) -> str | None:
    """Format check on a canonical value. Returns an error message or None."""
    if label == "NATIONAL_ID":
        if not re.fullmatch(r"\d{12}", norm):
            return "not 12 digits"
        if norm[:3] not in PROVINCES:
            return f"province code {norm[:3]} not in list"
        c = int(norm[3])
        if c > 3:
            return f"century/gender digit {c} implies birth after 2099"
        year = (1900 if c < 2 else 2000) + int(norm[4:6])
        if year > TODAY.year:
            return f"birth year {year} in the future"
        return None
    if label == "TAX_CODE":
        return None if mst_ok(norm) else "MST length or checksum invalid"
    if label == "PHONE":
        return None if re.fullmatch(r"\+84\d{9,10}", norm) and norm_phone(norm) else "not a valid VN mobile or landline"
    if label == "CARD_NUMBER":
        return None if LABEL_RE[label].match(norm) and luhn_ok(norm) else "length or Luhn invalid"
    if label == "DATE_OF_BIRTH":
        if re.fullmatch(r"(19|20)\d{2}", norm):
            return None if int(norm) <= TODAY.year else "birth year in the future"
        try:
            d = dt.date.fromisoformat(norm)
        except ValueError:
            return "not an ISO date"
        return "birth date in the future" if d > TODAY else None
    if label == "IP_ADDRESS":
        try:
            ipaddress.ip_address(norm)
            return None
        except ValueError:
            return "not an IP address"
    if label in LABEL_RE:
        return None if LABEL_RE[label].match(norm) else f"does not match {label} format"
    return None


def fold_same_length(s: str) -> str:
    """fold() one character at a time, so offsets into `s` still hold; '_' and '-' read as spaces
    (phone_number, so-dien-thoai)."""
    out = []
    for c in s:
        f = fold(c)
        out.append(" " if c in "_-" else f if len(f) == 1 else c.lower() if len(c.lower()) == 1 else " ")
    return "".join(out)


def span_ctx(texts: tuple[str, str], s: dict) -> str | None:
    """strong, weak or none: the best keyword level, over the span's label and alt labels, within the ctx
    window around it. `texts` is (folded, lowered) from ctx_text, both with every tagged item blanked."""
    labels = [l for l in [s["label"], *s.get("alt_labels", [])] if l in CTX_KW]
    if not labels:
        return None
    lo, hi = max(0, s["start"] - CTX_WINDOW["before"]), s["end"] + CTX_WINDOW["after"]
    windows = [t[lo:s["start"]] + " \n " + t[s["end"]:hi] for t in texts]
    for level in ("strong", "weak"):
        if any(rx and rx.search(w) for l in labels for rx, w in zip(CTX_KW[l][level], windows)):
            return level
    return "none"


DATE_SHAPE = re.compile(r"\d{1,4}\s*[/.-]\s*\d{1,2}|\d{1,2}\s*thang\s*\d{1,2}|\b(?:19|20)\d{2}\b")


def lookalike_of(text: str) -> list[str]:
    """The regex labels whose value shape a look-alike has, that is, the detectors it can fool: a 12-digit
    number is shaped like a citizen ID, a 16-digit one like a card number whatever its Luhn digit."""
    t, d, out = text.strip(), digits(text), []
    if re.fullmatch(r"\+?\d[\d .()-]*\d", t):
        if len(d) == 12:
            out += ["NATIONAL_ID", "DRIVER_LICENSE"]
        if len(d) == 9:
            out.append("OLD_NATIONAL_ID")
        if len(d) == 10:
            out.append("SOCIAL_INSURANCE")
        if norm_phone(t) and not NOT_PHONE_RE.match(d):
            out.append("PHONE")
        if mst_ok(d):
            out.append("TAX_CODE")
        if 13 <= len(d) <= 19:
            out.append("CARD_NUMBER")
    elif re.fullmatch(r"[A-Za-z0-9 .-]+", t):
        canon = re.sub(r"[^A-Z0-9]", "", t.upper())
        if re.search(r"[A-Z]", canon) and re.search(r"\d", canon):
            out += [l for l in ("PASSPORT", "LICENSE_PLATE", "HEALTH_INSURANCE") if LABEL_RE[l].match(canon)]
    if LABEL_RE["EMAIL"].match(t):
        out.append("EMAIL")
    try:
        ipaddress.ip_address(t)
        out.append("IP_ADDRESS")
    except ValueError:
        pass
    if len(t) <= 24 and DATE_SHAPE.search(fold(t)) and norm_dob(t):
        out.append("DATE_OF_BIRTH")
    return out


def placeholder_like(d: str) -> bool:
    """True for sample-looking digit strings: known samples, 6+ identical or sequential digits."""
    if d in SAMPLE_VALUES:
        return True
    run_same = run_up = run_down = 1
    for a, b in zip(d, d[1:]):
        x, y = int(a), int(b)
        run_same = run_same + 1 if y == x else 1
        run_up = run_up + 1 if y == (x + 1) % 10 else 1
        run_down = run_down + 1 if y == (x - 1) % 10 else 1
        if max(run_same, run_up, run_down) >= 6:
            return True
    return False


# ---------------------------------------------------------------- value generators
def gen_tax_code(rng, company: bool = False) -> str:
    """A checksum-valid 10-digit tax code that does not look like a sample."""
    prefixes = FORMATS["tax_code_prefixes"]["company" if company else "personal"]
    while True:
        head = rng.choice(prefixes)
        body = head + "".join(rng.choice("0123456789") for _ in range(9 - len(head)))
        check = 10 - sum(w * int(c) for w, c in zip(FORMATS["mst_weights"], body)) % 11
        code = body + str(check)
        if check < 10 and mst_ok(code) and not placeholder_like(code):
            return code


def gen_card_number(rng, bank: str | None = None, scheme: str = "napas") -> str:
    """A Luhn-valid 16-digit card number: on a Napas BIN (domestic), or in the issuer range of an
    international scheme (visa, mastercard, jcb)."""
    bins = {k: v for k, v in FORMATS["napas_bins"].items() if not k.startswith("_")}
    while True:
        head = rng.choice(FORMATS["intl_card_prefixes"][scheme]) if scheme != "napas" else \
            bins[bank] if bank else rng.choice(sorted(bins.values()))
        body = head + "".join(rng.choice("0123456789") for _ in range(15 - len(head)))
        code = next(body + c for c in "0123456789" if luhn_ok(body + c))
        if not placeholder_like(code):
            return code


# ---------------------------------------------------------------- tagged text -> record
def parse_tagged(tagged: str):
    """Return (text, spans, negatives, secrets). Offsets are Unicode code points into the NFC text.
    A secret may contain '|' (a password); a span or look-alike may not."""
    tagged = nfc(tagged)
    out, spans, negs, secrets, pos = [], [], [], [], 0
    cursor = 0
    for m in TAG_RE.finditer(tagged):
        chunk = tagged[pos:m.start()]
        out.append(chunk)
        cursor += len(chunk)
        family, kind, label, alts, ref, surface = m.groups()
        item = {"start": cursor, "end": cursor + len(surface), "text": surface}
        if family == "SECRET" or (family == "NEG" and kind in NEG_AS_SECRET):
            secrets.append({**item, "kind": kind})
        elif family == "NEG":
            negs.append({**item, "kind": kind})
        else:
            spans.append({**item, "label": label, "alt_labels": [a for a in alts.split("+") if a], "ref": ref})
        out.append(surface)
        cursor += len(surface)
        pos = m.end()
    out.append(tagged[pos:])
    text = "".join(out)
    if OPEN in text or CLOSE in text or "|" in "".join(s["text"] for s in spans + negs):
        raise ValueError("malformed or nested tag")
    return text, spans, negs, secrets


def ctx_text(text: str, items: list[dict]) -> tuple[str, str]:
    """The text folded and lowercased, each with every tagged item blanked: what span_ctx searches."""
    out = []
    for t in (fold_same_length(text), "".join(c.lower() if len(c.lower()) == 1 else c for c in text)):
        chars = list(t)
        for it in items:
            chars[it["start"]:it["end"]] = " " * (it["end"] - it["start"])
        out.append("".join(chars))
    return out[0], out[1]


def to_record(gen: dict, card: dict, meta: dict) -> dict:
    text, spans, negs, secrets = parse_tagged(gen["tagged_text"])
    ctx_texts = ctx_text(text, spans + negs + secrets)
    attrs = {a["ref"]: a for a in gen.get("attrs") or []}
    used = set()
    for s in spans:
        ref = s.pop("ref")
        a = attrs.get(ref, {}) if ref else {}
        if ref:
            if ref not in attrs:
                raise ValueError(f"tag ref #{ref} has no attrs entry")
            used.add(ref)
            s["group"] = ref
        s["form"] = a.get("form") or "complete"
        s["disclosed"] = a.get("disclosed", True) is not False
        if a.get("owner") == "org":
            s["owner"] = "org"
        norm = a.get("normalized")
        if not norm and s["form"] == "complete":
            norm = auto_normalize(s["label"], s["text"])
        if norm:
            s["normalized"] = norm
        if not s["alt_labels"]:
            del s["alt_labels"]
        s["tier"] = "org" if s.get("owner") == "org" else TIER.get(s["label"], "basic")
        ctx = span_ctx(ctx_texts, s)
        if ctx:
            s["ctx"] = ctx
    for n in negs:
        shapes = lookalike_of(n["text"])
        if shapes:
            n["confusable_with"] = shapes
    unused = set(attrs) - used
    if unused:
        raise ValueError(f"attrs without a tag: {sorted(unused)}")
    axes = {k: card[k] for k in ("fmt", "domain", "register", "diacritics", "casing", "num_fmt", "ctx_kw",
                                  "code_switch", "density", "length", "address_era")}
    return {
        "id": meta["id"], "text": text,
        "lang": "vi" if card["code_switch"] in ("none", "light") else "vi-en",
        "axes": axes, "spans": spans, "negatives": negs, "secrets": secrets,
        "has_pii": any(s["disclosed"] for s in spans),
        "persona_id": gen.get("persona_id"),
        "provenance": {"stage": meta["stage"], "model": meta["model"], "prompt_version": meta["prompt_version"],
                       "axis_card_id": card["axis_card_id"], "value_pack_id": meta.get("value_pack_id"),
                       "batch_id": meta.get("batch_id"), **({"effort": meta["effort"]} if meta.get("effort") else {})},
        "review": {"status": "pending"}, "split": None,
    }


def to_tagged(rec: dict):
    """Stored record -> (tagged_text, attrs), the form shown to reviewers. Round-trips with to_record."""
    items = [(s["start"], s["end"], s, None) for s in rec["spans"]] + \
            [(n["start"], n["end"], n, "NEG") for n in rec.get("negatives", [])] + \
            [(x["start"], x["end"], x, "SECRET") for x in rec.get("secrets", [])]
    out, pos, attrs, refs = [], 0, [], {}
    for start, end, it, family in sorted(items, key=lambda x: x[0]):
        out.append(rec["text"][pos:start])
        if family:
            head = f"{family}:{it['kind']}"
        else:
            head = "+".join([it["label"], *it.get("alt_labels", [])])
            plain = it["form"] == "complete" and it["disclosed"] and it.get("owner") != "org"
            if not plain:
                key = it.get("group") or f"r{len(refs) + 1}"
                if key not in refs:
                    refs[key] = True
                    a = {"ref": key, "form": it["form"], "disclosed": it["disclosed"], "owner": it.get("owner", "person")}
                    if it.get("normalized") and it["form"] != "complete":
                        a["normalized"] = it["normalized"]
                    attrs.append(a)
                head += f"#{key}"
        out.append(f"{OPEN}{head}|{it['text']}{CLOSE}")
        pos = end
    out.append(rec["text"][pos:])
    return "".join(out), attrs


# identifiers a generator may never make up when a value pack is supplied (dates of birth, usernames
# and internal codes of other people in the scene may be invented)
PACK_ONLY = STRUCTURED - {"DATE_OF_BIRTH", "OTHER_ID", "IP_ADDRESS", "DEVICE_ID"}


C05_ALTERED_MAX = 2  # a value this close to a pack value of the same label is that value written wrongly


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def pack_canon(label: str, value: str) -> str:
    """One comparable form per label, so that styling (dots, spaces, +84 or 0) is not counted as a difference."""
    if label == "PHONE":
        d = digits(value)
        return "84" + d[1:] if d.startswith("0") else d
    if label in DIGIT_LABELS:
        return digits(value)
    return value.lower() if label == "EMAIL" else re.sub(r"[^0-9a-z]", "", value.lower())


def card_issues(rec: dict, card: dict, pack: dict | None = None, strict: bool = True):
    """C01-C07: the record against its card and against its value pack. C05 is fatal in bulk, where the
    pack is the only allowed source of identifiers, and a warning in the seed stage, where other
    people in the scene may carry invented ones. A value within C05_ALTERED_MAX edits of a pack value
    of the same label is that pack value written wrongly, which is fatal in both stages. The message
    says which case it is: the pack has no such label, or it has another value for it. A span is in
    the pack when it equals a pack value as written or, for labels whose value is a number, by its
    digits; for the others (EMAIL, PASSPORT, HEALTH_INSURANCE, LICENSE_PLATE) by letters and digits,
    so a value that shares only its digits with a pack value, or has none, is not taken as that value.
    C06: a secret kind the card requires is missing (fatal). C07: the card asks for a look-alike shaped like
    a regex label and no look-alike has that shape (warning)."""
    issues = []
    labels = {s["label"] for s in rec["spans"]} | {a for s in rec["spans"] for a in s.get("alt_labels", [])}
    for l in card.get("labels_required", []):
        if l not in labels:
            issues.append(("F", "C01", f"required label {l} missing"))
    forms = {s["form"] for s in rec["spans"]}
    for f in card.get("form_targets", []):
        if f not in forms:
            issues.append(("F", "C02", f"required form {f} missing"))
    if card.get("disclosed_example") and not any(not s["disclosed"] for s in rec["spans"]):
        issues.append(("F", "C02", "card requires a disclosed=false example span"))
    secret_kinds = {x["kind"] for x in rec.get("secrets", [])}
    kinds = {n["kind"] for n in rec["negatives"]} | secret_kinds  # cards before v3 list otp among negatives
    for k in card.get("negatives_required", []):
        if k not in kinds:
            issues.append(("W", "C03", f"required negative kind {k} missing"))
    for k in card.get("secrets_required", []):
        if k not in secret_kinds:
            issues.append(("F", "C06", f"required secret {k} missing"))
    for label in card.get("confusables_required", []):
        if not any(label in n.get("confusable_with", []) for n in rec["negatives"]):
            issues.append(("W", "C07", f"no look-alike shaped like {label}"))
    if rec["provenance"]["axis_card_id"] != card["axis_card_id"]:
        issues.append(("F", "C04", "axis_card_id mismatch"))
    if pack is not None:
        allowed, by_label = set(), {}

        def collect(key, val):  # packs nest: OTHER_ID {kind, value}, ADDRESS by era, ORG, OTHER_PEOPLE
            if isinstance(val, list):
                for v2 in val:
                    collect(key, v2)
            elif isinstance(val, dict):
                for k2, v2 in val.items():
                    collect(k2 if k2 in LABELS else key, v2)
            elif isinstance(val, str):
                allowed.update({val, val.lower(), digits(val), auto_normalize(key, val) or val})
                if key == "PHONE":
                    allowed.add("0" + digits(val)[2:])
                by_label.setdefault("CARD_NUMBER" if key == "CARD_NUMBER_INTL" else key, set()).add(val)
        for k, val in pack.items():
            if k in ("LOOKALIKES", "SECRETS", "CONFUSABLES", "notes", "value_pack_id"):
                continue
            collect(k, val)
        pack_values = [v for vals in by_label.values() for v in vals]
        for s in rec["spans"]:
            if s["label"] in PACK_ONLY and s["disclosed"] and s.get("owner") != "org":
                n = s.get("normalized") or s["text"]
                if s["label"] in DIGIT_LABELS | {"PHONE"}:  # a number: its digits decide, whatever the styling
                    in_pack = bool(digits(n)) and digits(n) in allowed
                else:  # letters count too: equal digits, or no digits on both sides, is not a match
                    canon = pack_canon(s["label"], n)
                    in_pack = any(canon == pack_canon(s["label"], v) for v in pack_values)
                if not ({n, n.lower()} & allowed or in_pack):
                    near = min(((edit_distance(pack_canon(s["label"], n), pack_canon(s["label"], v)), v)
                                for v in by_label.get(s["label"], ())), default=None)
                    if near and near[0] <= C05_ALTERED_MAX:  # a pack value with changed characters: a defect in every stage
                        issues.append(("F", "C05", f"{s['label']} {n} is not in the value pack: it differs from the "
                                                   f"pack value {near[1]} in {near[0]} character(s)"))
                    else:
                        why = f"the pack has another {s['label']}" if near else f"the pack has no {s['label']}"
                        issues.append(("F" if strict else "W", "C05", f"{s['label']} {n} is not in the value pack ({why})"))
    return issues


# ---------------------------------------------------------------- validators
DISTRICT_STRONG = re.compile(r"(quận|huyện|thị xã)\s|\bq\.?\s?\d|\bQ\.\s?\S|\bH\.\s?\S|\btx\.", re.I)
DISTRICT_WEAK = re.compile(r"(?<!phuong )(?<!phường )(?<!duong )(?<!đường )(?<!pho )(?<!phố )(?<!xa )(?<!xã )\b(quan|huyen|thi xa)\s", re.I)
# a provincial city followed by its province ("thành phố Vinh, tỉnh Nghệ An") is a district-level unit
CITY_LEVEL = re.compile(r"(thanh pho|tp\.?|thi xa|tx\.?)\s*[^,;]+[,;]\s*(tinh|t\.)\s", re.I)


def _district_cities():
    """Names of pre-2025 district-level cities from the gazetteer, for abbreviated forms like 'TP Vinh, Nghệ An'."""
    path = ROOT / "assets" / "gazetteer.json"
    if not path.exists():
        return None
    areas = json.loads(path.read_text(encoding="utf-8"))["areas"]
    top = {fold(a["province_new"]) for a in areas}
    names = {fold(re.sub(r"^(thành phố|thị xã)\s+", "", a["district_old"])) for a in areas
             if a["district_old"].startswith(("thành phố", "thị xã"))}
    names = {n for n in names if "tp. " + n not in top and "thanh pho " + n not in top}
    return re.compile(r"(thanh pho|tp\.?|thi xa|tx\.?)\s*(" + "|".join(sorted(map(re.escape, names))) + r")\b") if names else None


DISTRICT_CITY = _district_cities()
CANDIDATE_NUM = re.compile(r"\+?\d[\d .\-()]{5,}\d")
LENGTH_BANDS = {"short": (1, 60), "medium": (60, 200), "long": (200, 600), "xlong": (600, 1500)}
TELEX_SLIP_RE = re.compile(
    r"\b\w*(?:dd[aeiouyà-ỹ]|(?:aa|ee|oo|uw|ow|aw)(?:[bcdfghklmnpqrstvwxz]*[sfrxjw]?)?\b"
    r"|[aeiouyà-ỹ][bcdfghklmnpqrstvwxz]{1,2}[sfrxjw]\b|[aeiouyà-ỹ][sfrxjw][bcdfghklmnpqrstvwxz]+\b)\w*", re.I
)
VI_CARRIER_WORDS = {
    "khong", "duoc", "cua", "nhung", "nhieu", "nguoi", "ngay", "thang", "nam", "giup", "chao",
    "gui", "nha", "nhe", "voi", "cho", "nay", "rat", "dang", "phai", "theo", "trong", "tai", "khi",
    "sau", "truoc", "nhu", "vay", "the", "nua", "roi", "chua", "da", "se", "la", "co", "va", "de",
    "tu", "den", "ve", "bi", "ma", "thi", "neu", "vi", "hay", "hoac", "con", "anh", "chi", "em",
    "ong", "ba", "chu", "bac", "minh", "toi", "ban", "ho", "chung", "ko", "hok", "dc", "mk", "mik",
    "bit", "zoi", "rui", "lun", "ne", "oi", "xong", "luon", "qua", "lam", "sao", "dau",
}
EN_CARRIER_WORDS = {
    "the", "and", "for", "with", "that", "this", "from", "your", "have", "been", "will", "please",
    "would", "could", "should", "about", "into", "their", "there", "which", "when", "what", "where",
    "here", "just", "need", "help", "send", "check", "below", "dear", "hello", "thanks", "thank",
    "sorry", "confirm", "update", "details", "attached", "regarding", "however", "also", "still",
    "only", "after", "before", "under", "between", "through", "during", "without", "because",
    "my", "our", "we", "you", "they", "she", "his", "her", "are", "was", "were", "has", "had",
    "not", "but", "can", "all", "any", "some", "more", "very", "now", "then", "out", "off", "is",
    "it", "of", "to", "in", "on", "at", "by", "as", "be", "or", "if", "an", "up", "so", "do", "no",
    "yes", "while", "claim", "report", "notice", "subject", "system", "service", "mode", "account",
    "lease", "agreement", "policy", "general", "customer", "support", "summary", "review",
    "template", "draft", "request", "scheduled", "maintenance", "network", "message", "document",
    "file", "error", "logged",
}


class _SchemaErr:
    def __init__(self, message: str):
        self.message = message


class _StdlibValidator:
    """Draft 2020-12 subset validator for V01 when `jsonschema` is not installed."""
    def __init__(self, schema: dict):
        self.schema = schema

    def _check(self, inst, sch, path="$"):
        if "$ref" in sch:
            ref = sch["$ref"]
            if ref.startswith("#/$defs/"):
                yield from self._check(inst, self.schema["$defs"][ref.split("/")[-1]], path)
                return
        if "type" in sch:
            ts = sch["type"] if isinstance(sch["type"], list) else [sch["type"]]
            ok = any(
                (t == "null" and inst is None)
                or (t == "boolean" and isinstance(inst, bool))
                or (t == "integer" and isinstance(inst, int) and not isinstance(inst, bool))
                or (t == "number" and isinstance(inst, (int, float)) and not isinstance(inst, bool))
                or (t == "string" and isinstance(inst, str))
                or (t == "array" and isinstance(inst, list))
                or (t == "object" and isinstance(inst, dict))
                for t in ts
            )
            if not ok:
                yield _SchemaErr(f"{path}: expected {ts}, got {type(inst).__name__}")
                return
        if "const" in sch and inst != sch["const"]:
            yield _SchemaErr(f"{path}: expected const {sch['const']!r}")
        if "enum" in sch and inst not in sch["enum"]:
            yield _SchemaErr(f"{path}: {inst!r} not in enum")
        if isinstance(inst, str):
            if "minLength" in sch and len(inst) < sch["minLength"]:
                yield _SchemaErr(f"{path}: string shorter than minLength {sch['minLength']}")
            if "pattern" in sch and not re.search(sch["pattern"], inst):
                yield _SchemaErr(f"{path}: {inst!r} does not match {sch['pattern']!r}")
        if isinstance(inst, (int, float)) and not isinstance(inst, bool):
            if "minimum" in sch and inst < sch["minimum"]:
                yield _SchemaErr(f"{path}: {inst} < minimum {sch['minimum']}")
            if "maximum" in sch and inst > sch["maximum"]:
                yield _SchemaErr(f"{path}: {inst} > maximum {sch['maximum']}")
        if isinstance(inst, list):
            if "minItems" in sch and len(inst) < sch["minItems"]:
                yield _SchemaErr(f"{path}: fewer than {sch['minItems']} items")
            if "items" in sch:
                for i, item in enumerate(inst):
                    yield from self._check(item, sch["items"], f"{path}[{i}]")
        if isinstance(inst, dict):
            for req in sch.get("required", []):
                if req not in inst:
                    yield _SchemaErr(f"{path}: missing required property {req!r}")
            props = sch.get("properties", {})
            addl = sch.get("additionalProperties", True)
            for k, v in inst.items():
                if k in props:
                    yield from self._check(v, props[k], f"{path}.{k}")
                elif addl is False:
                    yield _SchemaErr(f"{path}: unexpected property {k!r}")
                elif isinstance(addl, dict):
                    yield from self._check(v, addl, f"{path}.{k}")

    def iter_errors(self, inst):
        yield from self._check(inst, self.schema)


def _distinct_pii_pieces(disclosed: list[dict]) -> int:
    """Count distinct disclosed PII pieces, collapsing variants/repeats of the same person or value."""
    keys, persons = set(), []
    for s in disclosed:
        if s["label"] == "PERSON":
            persons.append(fold(s["text"]))
        elif s.get("group"):
            keys.add((s["label"], "grp:" + s["group"]))
        else:
            keys.add((s["label"], fold(s.get("normalized") or s["text"])))
    distinct_p = []
    for p in sorted(set(persons), key=len, reverse=True):
        ptoks = re.findall(r"\w+", p)
        if not any(all(t in (ft := re.findall(r"\w+", fp)) or (len(t) == 1 and t in {x[0] for x in ft})
                       for t in ptoks) for fp in distinct_p):
            distinct_p.append(p)
    return len(keys) + len(distinct_p)


def _num_style(t: str) -> str:
    if re.match(r"\(?\+?84", t):
        return "intl"
    if "." in t:
        return "dotted"
    if "-" in t:
        return "dashed"
    if " " in t:
        return "spaced"
    return "plain" if t.isdigit() else "other"


def validate_record(rec: dict, persona: dict | None = None, schema_validator=None,
                    pack: dict | None = None, household: list[dict] | None = None):
    I = []  # (level, code, message)
    add = lambda lvl, code, msg: I.append((lvl, code, msg))
    text, spans, negs, ax = rec["text"], rec["spans"], rec.get("negatives", []), rec["axes"]
    secrets = rec.get("secrets", [])

    if schema_validator:  # V01
        for e in schema_validator.iter_errors(rec):
            add("F", "V01", f"schema: {e.message[:120]}")
    if text != nfc(text) or OPEN in text or CLOSE in text or re.search(r"[\x00-\x08\x0b-\x1f]", text):  # V02
        add("F", "V02", "text not NFC, contains tag characters, or control characters")

    for s in spans + negs + secrets:  # V03
        if text[s["start"]:s["end"]] != s["text"] or not s["text"].strip():
            add("F", "V03", f"offsets do not match text for {s['text']!r}")
    ordered = sorted(spans + negs + secrets, key=lambda s: (s["start"], s["end"]))  # V05 / V19
    for a, b in zip(ordered, ordered[1:]):
        if b["start"] < a["end"]:
            add("F", "V05", f"overlap: {a['text']!r} and {b['text']!r}")

    covered = [(s["start"], s["end"]) for s in spans]
    inside = lambda i, j: any(a <= i and j <= b for a, b in covered)
    known, pm = {}, {}
    for s in spans:
        label, form, norm = s["label"], s["form"], s.get("normalized")
        if label not in LABELS:  # V07
            add("F", "V07", f"unknown label {label}")
            continue
        for alt in s.get("alt_labels", []):
            if alt not in LABELS:
                add("F", "V07", f"unknown alt label {alt}")
        if not s["disclosed"]:
            continue
        if label in STRUCTURED and label not in ("OTHER_ID", "DEVICE_ID"):
            if not norm:  # V18
                add("F", "V18", f"{label} {s['text']!r} ({form}) has no canonical value")
            else:
                err = value_error(label, norm)  # V06
                if err:
                    add("F", "V06", f"{label} {norm}: {err}")
                elif persona and s.get("owner") != "org" and label in ("NATIONAL_ID", "DATE_OF_BIRTH"):
                    pm.setdefault(label, []).append(persona_mismatch(label, norm, persona))
                for alt in s.get("alt_labels", []):
                    if label == "NATIONAL_ID" and alt in ("TAX_CODE", "SOCIAL_INSURANCE"):
                        # the 12-digit CCCD is the personal tax code from 1 Jul 2025 (Circular 86/2024/TT-BTC)
                        # and the social insurance number from 1 Aug 2025 (Official Letter 1804/BHXH-QLT)
                        continue
                    alt_norm = norm_phone(s["text"]) if alt == "PHONE" else norm
                    err = value_error(alt, alt_norm or "")
                    if err:
                        add("F", "V06", f"alt {alt} {norm}: {err}")
                surface = s["text"]
                if label == "PHONE" and form != "complete":  # a masked or partial +84 form reads like its 0 form
                    surface = re.sub(r"^\s*\(?\+84\)?[ .\-]?", "0", surface)
                nd, td = digits(norm), digits(surface)  # V18 by form
                if label == "PHONE":
                    nd = "0" + nd[2:]
                    td = "0" + td[2:] if td.startswith("84") and len(td) > 10 else td
                if label != "DATE_OF_BIRTH" and nd:
                    # a partial or masked phone may show its 84 prefix without the plus sign
                    # (84706***017 for +84706489017), so it is read against both the 0 and the 84 form
                    readings = (nd, "84" + nd[1:]) if label == "PHONE" else (nd,)
                    if form == "complete" and td != nd:
                        add("F", "V18", f"{label} normalized {norm} disagrees with text {s['text']!r}")
                    if form == "partial" and td and not any(td in r for r in readings):
                        add("F", "V18", f"{label} partial {s['text']!r} is not part of {norm}")
                    if form == "masked":
                        pat = "".join(c if c.isdigit() else ".*" if c in "*xX•#_" else "" for c in surface)
                        pat = re.sub(r"(\.\*)+", ".*", pat) or ".*"
                        if not any(re.fullmatch(pat, r) for r in readings):
                            add("F", "V18", f"{label} masked {s['text']!r} is not consistent with {norm}")
                if placeholder_like(nd):  # V08
                    add("F", "V08", f"{label} {norm} looks like a placeholder")
                if len(nd) >= 8:
                    known[nd] = label
            if label == "PHONE" and NOT_PHONE_RE.match(digits(s["text"])):
                add("F", "V08", f"hotline {s['text']!r} labeled PHONE")
        if label == "EMAIL" and s["text"].split("@")[-1].lower() in FORMATS["sample_domains"]:
            add("F", "V08", f"sample e-mail domain in {s['text']!r}")
        if label == "PERSON" and fold(s["text"]) in FORMATS["sample_names"]:
            add("F", "V08", f"sample name {s['text']!r}")

    groups = {}  # split fragments must rebuild the canonical value
    for s in spans:
        if s["form"] == "split" and s.get("group") and s.get("normalized"):
            groups.setdefault((s["group"], s["normalized"], s["label"]), []).append(digits(s["text"]))
    for (g, norm, label), parts in groups.items():
        nd = digits(norm)
        # a split phone may carry its country code as a piece (+84 | 852434150), like a masked or partial one
        readings = ("0" + nd[2:], nd) if label == "PHONE" else (nd,)
        if "".join(parts) not in readings:
            add("F", "V18", f"split group #{g}: fragments {parts} do not rebuild {norm}")

    for m in CANDIDATE_NUM.finditer(text):  # V04 unannotated repeats of a disclosed identifier
        d = digits(m.group())
        d = "0" + d[2:] if d.startswith("84") and len(d) in (11, 12) else d
        if d in known and not inside(m.start(), m.end()):
            add("F", "V04", f"unannotated mention of {known[d]} {m.group()!r} at {m.start()}")
    for name in {s["text"] for s in spans if s["label"] == "PERSON" and s["disclosed"] and " " in s["text"]}:
        for m in re.finditer(r"(?<!\w)" + re.escape(name) + r"(?!\w)", text):
            if not inside(m.start(), m.end()):
                add("W", "V04", f"possible unannotated mention of PERSON {name!r} at {m.start()}")

    disclosed = [s for s in spans if s["disclosed"]]  # V10
    if rec["has_pii"] != bool(disclosed):
        add("F", "V10", "has_pii disagrees with spans")
    if ax["density"] == "zero" and (disclosed or not negs):
        add("F", "V10", "density=zero needs no disclosed span and at least one negative")
    if ax["density"] != "zero" and not disclosed:
        add("F", "V10", f"density={ax['density']} but no disclosed span")
    if ax["density"] != "zero" and disclosed:
        pieces = _distinct_pii_pieces(disclosed)
        if ax["density"] == "single" and pieces != 1:
            add("W", "V10", f"density=single expects 1 distinct PII piece, found {pieces}")
        elif ax["density"] == "medium" and not (2 <= pieces <= 5):
            add("W", "V10", f"density=medium expects 2-5 distinct PII pieces, found {pieces}")
        elif ax["density"] == "dense" and pieces < 6:
            add("W", "V10", f"density=dense expects >=6 distinct PII pieces, found {pieces}")
        elif ax["density"] == "overlapping":
            sps = sorted(disclosed, key=lambda s: s["start"])
            has_dual = any(s.get("alt_labels") for s in sps)
            has_adj = any(
                (gap := text[a["end"]:b["start"]]) == ""
                or (re.fullmatch(r"[\s/\-|:;,.]{1,3}", gap) and any(c in gap for c in "/-|"))
                for a, b in zip(sps, sps[1:])
            )
            ptoks = {t for s in sps if s["label"] == "PERSON" for t in re.findall(r"[a-z]{2,}", fold(s["text"]))}
            has_handle = any(s["label"] in ("EMAIL", "USERNAME") and any(t in fold(s["text"]) for t in ptoks) for s in sps)
            has_neg = any(min(abs(s["start"] - ng["end"]), abs(ng["start"] - s["end"])) <= 5 for s in sps for ng in negs)
            if not (has_dual or has_adj or has_handle or has_neg):
                add("W", "V10", "density=overlapping but no dual-role, adjacent-ID, name-in-handle, or PII-next-to-lookalike pattern found")

    for x in secrets:  # V22 secrets: kind, format, invented key prefixes, no untagged repeat
        kind = x.get("kind")
        if kind not in SECRET_KINDS:
            add("F", "V22", f"unknown secret kind {kind!r}")
            continue
        if not SECRET_RE[kind].match(x["text"]):
            add("F", "V22", f"secret {kind} {x['text']!r} does not match its format")
        if kind == "api_key" and x["text"].lower().startswith(DENIED_KEY_PREFIXES):
            add("F", "V22", f"api_key {x['text'][:12]!r}... starts with a real provider's prefix; use an invented one")
        if kind in ("otp", "pin") and placeholder_like(digits(x["text"])):
            add("F", "V22", f"secret {kind} {x['text']!r} looks like a placeholder")
        for m in re.finditer(r"(?<!\w)" + re.escape(x["text"]) + r"(?!\w)", text):
            if not any(o["start"] <= m.start() and m.end() <= o["end"] for o in secrets):
                add("F", "V22", f"unannotated repeat of secret {kind} {x['text']!r} at {m.start()}")
                break

    if ax["ctx_kw"] == "none":  # V23 the card asks for identifiers without introducing words
        keyed = sorted({s["label"] for s in disclosed if s.get("ctx") == "strong"})
        if keyed:
            add("W", "V23", f"ctx_kw=none but a keyword introduces {', '.join(keyed)}")

    dia = sum(1 for c in text if c.isalpha() and has_diacritics(c))  # V11
    if ax["diacritics"] == "none" and dia:
        bad = sorted({w for w in re.findall(r"\w+", text) if has_diacritics(w)})[:5]
        add("F", "V11", f"diacritics=none but found {bad}")
    if ax["diacritics"] in ("full", "mixed", "telex_leftover") and not dia:
        # An english_carrier text is English; only its names and addresses are Vietnamese. With none of
        # those in it nothing can carry a diacritic, and the axis governs nothing. With one, the missing
        # marks are a warning, since a foreigner's name has none either.
        named = sorted({s["label"] for s in spans if s["label"] in VIET_TEXT_LABELS})
        if ax["code_switch"] != "english_carrier":
            add("F", "V11", f"diacritics={ax['diacritics']} but text has none")
        elif named:
            add("W", "V11", f"diacritics={ax['diacritics']}, english_carrier: no diacritics although the text has {', '.join(named)}")
    if ax["diacritics"] == "mixed" and dia and all(has_diacritics(w) or fold(w) == w.lower() and len(w) < 2
                                                    for w in re.findall(r"[^\W\d_]+", text)):
        add("W", "V11", "diacritics=mixed but no unaccented word found")
    if ax["diacritics"] == "telex_leftover" and dia and not TELEX_SLIP_RE.search(text):
        add("W", "V11", "diacritics=telex_leftover but no Telex typing slip detected")

    if ax["fmt"] == "json":  # V12 card compliance
        try:
            json.loads(text)
        except ValueError:
            add("F", "V12", "fmt=json but text does not parse as JSON")
    if ax["fmt"] == "table_csv":
        rows = [row for row in csv.reader(io.StringIO(text.strip())) if row]
        if len(rows) < 2 or len({len(row) for row in rows}) != 1:
            add("F", "V12", f"fmt=table_csv has inconsistent or too few rows: widths={sorted({len(row) for row in rows})}")
    people = [s["text"] for s in disclosed if s["label"] == "PERSON"]
    if people and ax["casing"] == "lower" and any(p != p.lower() for p in people):
        add("F", "V12", "casing=lower but a PERSON span has capitals")
    if people and ax["casing"] == "upper" and not any(p == p.upper() and p != p.lower() for p in people):
        add("F", "V12", "casing=upper but no PERSON span is uppercase")
    if ax["casing"] == "mixed" and len(people) >= 2:
        cases = {"lower" if p == p.lower() else "upper" if p == p.upper() else "title" for p in people}
        if len(cases) < 2:
            add("W", "V12", f"casing=mixed but all PERSON spans have uniform casing {sorted(cases)}")
    nums = [s["text"] for s in disclosed if s["form"] == "complete" and s["label"] in DIGIT_LABELS | {"PHONE"}]
    phones = [s["text"] for s in disclosed if s["form"] == "complete" and s["label"] == "PHONE"]
    fmt_ok = {"plain": lambda t: t.isdigit(), "dotted": lambda t: "." in t, "spaced": lambda t: " " in t,
              "dashed": lambda t: "-" in t, "intl": lambda t: re.match(r"\(?\+?84", t) is not None}
    if ax["num_fmt"] in fmt_ok:
        pool = phones if ax["num_fmt"] == "intl" else nums
        if pool and not any(fmt_ok[ax["num_fmt"]](t) for t in pool):
            add("F", "V12", f"num_fmt={ax['num_fmt']} but no numeric span is written that way: {pool[:3]}")
    elif ax["num_fmt"] == "mixed" and len(nums) >= 2:
        styles = {_num_style(t) for t in nums}
        if len(styles) < 2:
            add("W", "V12", f"num_fmt=mixed but all numeric spans share one style {sorted(styles)}: {nums[:3]}")

    words = len(text.split())  # V13
    lo, hi = LENGTH_BANDS[ax["length"]]
    if not lo <= words <= hi * 1.15:
        add("W", "V13", f"{words} words outside the {ax['length']} band")

    masked = list(text)  # V16 language mix on carrier text (outside spans, negatives and secrets)
    for s in spans + negs + secrets:
        for i in range(s["start"], s["end"]):
            masked[i] = " "
    cwords = re.findall(r"[A-Za-zÀ-ỹ]{2,}", "".join(masked))
    vi_w = sum(1 for w in cwords if has_diacritics(w) or (w.lower() in VI_CARRIER_WORDS and w.lower() not in EN_CARRIER_WORDS))
    en_w = sum(1 for w in cwords if not has_diacritics(w) and w.lower() in EN_CARRIER_WORDS)
    cs = ax["code_switch"]
    if cs == "english_carrier" and vi_w >= 8 and vi_w / max(1, vi_w + en_w) > 0.35:
        add("W", "V16", f"code_switch=english_carrier but carrier has high Vietnamese share (vi={vi_w}, en={en_w})")
    elif cs == "heavy" and en_w < 3:
        add("W", "V16", f"code_switch=heavy but very few English carrier words found (en={en_w}, vi={vi_w})")
    elif cs == "none" and ax["fmt"] not in ("json", "code", "log") and en_w >= 8 and en_w / max(1, vi_w + en_w) > 0.30:
        add("W", "V16", f"code_switch=none but carrier has high English share (en={en_w}, vi={vi_w})")

    for s in disclosed:  # V17
        if s["label"] != "ADDRESS" or s["form"] != "complete":
            continue
        folded = fold(s["text"]) + " "
        strong = DISTRICT_STRONG.search(s["text"] + " ") or CITY_LEVEL.search(folded)
        weak = (not has_diacritics(s["text"]) and DISTRICT_WEAK.search(folded)) or (DISTRICT_CITY and DISTRICT_CITY.search(folded))
        if ax["address_era"] == "pre_2025" and not (strong or weak):
            add("F", "V17", f"pre_2025 address has no district level: {s['text']!r}")
        if ax["address_era"] == "post_2025" and (strong or weak):
            add("F" if strong else "W", "V17", f"post_2025 address has a district level: {s['text']!r}")

    if persona:  # V20
        name_tokens = set(re.findall(r"\w+", fold(persona.get("name", ""))))  # "Ye-jin" is two tokens, as in the span
        initials = {t[0] for t in name_tokens}
        variant = lambda p: all(t in name_tokens or (len(t) == 1 and t in initials) for t in re.findall(r"\w+", fold(p)))
        if name_tokens and people and not any(variant(p) for p in people):  # other people may be named too
            add("W", "V20", f"no PERSON span is a variant of persona name {persona['name']!r}: {people[:3]}")
        # Collect allowed OTHER_PEOPLE / household birth years, CCCDs, and phones so valid pack values do not trigger false V20 alarms
        other_people = list((pack or {}).get("OTHER_PEOPLE", []))
        other_years = {int(str(o["DATE_OF_BIRTH"])[:4]) for o in other_people if o.get("DATE_OF_BIRTH")}
        other_years |= {h["birth_year"] for h in (household or []) if h.get("birth_year")}
        other_ids = {digits(str(o["NATIONAL_ID"])) for o in other_people if o.get("NATIONAL_ID")}
        other_phones = {norm_phone(str(o["PHONE"])) for o in other_people if o.get("PHONE")}
        other_carriers = {h["carrier"] for h in (household or []) if h.get("carrier")}
        for label, res in pm.items():  # warn only when no span fits the persona AND none matches OTHER_PEOPLE/household
            if all(res):
                if label == "DATE_OF_BIRTH" and any(
                    s["label"] == "DATE_OF_BIRTH" and s.get("normalized") and int(s["normalized"][:4]) in other_years
                    for s in disclosed
                ):
                    continue
                if label == "NATIONAL_ID" and any(
                    s["label"] == "NATIONAL_ID" and s.get("normalized") and digits(s["normalized"]) in other_ids
                    for s in disclosed
                ):
                    continue
                add("W", "V20", f"no {label} fits the persona: {res[0]}")
        carrier = persona.get("carrier")
        phone_spans = [s for s in disclosed if s["label"] == "PHONE" and s.get("normalized") and s.get("owner") != "org"]
        got = [PREFIX_TO_CARRIER.get("0" + s["normalized"][3:5]) for s in phone_spans]
        got = [g for g in got if g]
        if carrier and got and carrier not in got:
            if not any(s["normalized"] in other_phones for s in phone_spans) and not (set(got) & other_carriers):
                add("W", "V20", f"no PHONE has a {carrier} prefix, the persona's carrier (found {sorted(set(got))})")
    return I


def validate_file(path: Path, personas: dict | None = None, quiet=False, packs: dict | None = None):
    schema = json.loads((ROOT / "schema" / "record.schema.json").read_text(encoding="utf-8"))
    try:
        import jsonschema
        sv = jsonschema.Draft202012Validator(schema)
    except ImportError:
        sv = _StdlibValidator(schema)
    recs = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    seen, ids, fatal_recs, counts = {}, set(), 0, {}
    for r in recs:
        pers = (personas or {}).get(r.get("persona_id"))
        hh = [personas[rel["persona_id"]] for rel in (pers or {}).get("relations", []) if personas and rel["persona_id"] in personas]
        pack = (packs or {}).get(r["provenance"]["axis_card_id"]) if packs else None
        issues = validate_record(r, pers, sv, pack=pack, household=hh)
        if r.get("id") in ids:  # V21 ids are unique within the file
            issues.append(("F", "V21", f"id {r['id']} is used by an earlier record"))
        ids.add(r.get("id"))
        for s in r["spans"]:  # V15 value reuse across personas inside one file
            n = s.get("normalized")
            if n and s["disclosed"] and s["label"] in STRUCTURED and len(digits(n)) >= 8:
                other = seen.setdefault(n, r.get("persona_id") or r["id"])
                if other != (r.get("persona_id") or r["id"]):
                    issues.append(("W", "V15", f"value {n} also used by {other}"))
        fatal = [i for i in issues if i[0] == "F"]
        fatal_recs += bool(fatal)
        for lvl, code, _ in issues:
            counts[(lvl, code)] = counts.get((lvl, code), 0) + 1
        if not quiet:
            print(f"{'FAIL' if fatal else 'ok  '} {r['id']}  spans={len(r['spans'])} negatives={len(r.get('negatives', []))}"
                  f" secrets={len(r.get('secrets', []))}")
            for lvl, code, msg in issues:
                print(f"     {lvl} {code} {msg}")
    print(f"\n{len(recs) - fatal_recs}/{len(recs)} records pass; issues by code: "
          + (", ".join(f"{l}:{c}x{n}" for (l, c), n in sorted(counts.items())) or "none"))
    return fatal_recs


# ---------------------------------------------------------------- commands
def cmd_build_prompts():
    src, out = ROOT / "prompts", ROOT / "prompts" / "rendered"
    out.mkdir(exist_ok=True)
    guide = (src / "label_guide.md").read_text(encoding="utf-8").strip()
    for name in ("seed_system_prompt", "bulk_system_prompt", "review_prompt"):
        body = (src / f"{name}.md").read_text(encoding="utf-8")
        if "{{LABEL_GUIDE}}" not in body:
            sys.exit(f"{name}.md has no {{{{LABEL_GUIDE}}}} marker")
        (out / f"{name}.txt").write_text(body.replace("{{LABEL_GUIDE}}", guide).strip() + "\n", encoding="utf-8")
        print("rendered", out / f"{name}.txt")


def prompt_version_of(table: dict, batch: str | None) -> str:
    """The prompt version a batch was generated with. `table` is seed/prompt_versions.json:
    {"current": "v2", "earlier": {"v1": ["fable_001-fable_022", ...]}}; a range covers one model's batches."""
    for version, ranges in (table.get("earlier") or {}).items():
        for rng in ranges:
            lo, hi = rng.split("-") if "-" in rng else (rng, rng)
            if batch and batch.rsplit("_", 1)[0] == lo.rsplit("_", 1)[0] and lo <= batch <= hi:
                return version
    return table["current"]


def record_id(stage: str, model: str, axis_card_id: str) -> str:
    """The record's id, from its stage, model and card: `ac-seed-000002` by Fable becomes
    `vipii-seed-claude-fable-5-2-seed-000002`. It does not depend on the record's position, so a record
    keeps its id in its per-batch file, in a merged file and after a retry, and ids from different
    batches never repeat. It assumes one record per card and model; convert rejects a second one."""
    slug = re.sub(r"[^a-z0-9.-]", "-", model.lower())
    card = re.sub(r"[^a-z0-9.-]", "-", axis_card_id.lower().removeprefix("ac-"))
    return f"vipii-{stage}-{slug}-{card}"


def cmd_convert(gen_path, cards_path, out_path, stage="seed", model="unknown", prompt_version=None, packs=None,
                assignments=None, prompt_versions=None, effort=None):
    gen = json.loads(Path(gen_path).read_text(encoding="utf-8"))
    gen = gen["records"] if isinstance(gen, dict) else gen
    cards = {c["axis_card_id"]: c for c in json.loads(Path(cards_path).read_text(encoding="utf-8"))}
    packs = json.loads(Path(packs).read_text(encoding="utf-8")) if packs else None  # {axis_card_id: pack}
    batch_of = {a["axis_card_id"]: a.get("batch") for a in json.loads(Path(assignments).read_text(encoding="utf-8"))} \
        if assignments else {}
    versions = json.loads(Path(prompt_versions).read_text(encoding="utf-8")) if prompt_versions else None
    if versions and not assignments and not prompt_version:
        sys.exit("--prompt_versions needs --assignments, which says the batch of each card")
    ok = bad = 0
    done = set()
    with open(out_path, "w", encoding="utf-8") as f:
        for g in gen:
            card = cards.get(g.get("axis_card_id"))
            try:
                if not card:
                    raise ValueError(f"unknown axis_card_id {g.get('axis_card_id')!r}")
                cid = card["axis_card_id"]
                if cid in done:
                    raise ValueError("a second record for this card; the record id would repeat")
                done.add(cid)
                rec = to_record(g, card, {
                    "id": record_id(stage, model, cid), "stage": stage, "model": model, "effort": effort,
                    "prompt_version": prompt_version or (prompt_version_of(versions, batch_of.get(cid)) if versions else "v1"),
                    "value_pack_id": (packs or {}).get(cid, {}).get("value_pack_id"), "batch_id": batch_of.get(cid)})
                issues = card_issues(rec, card, packs.get(card["axis_card_id"], {}) if packs is not None else None,
                                     strict=stage != "seed")
            except (ValueError, KeyError) as e:
                bad += 1
                print(f"REJECT {g.get('axis_card_id')}: {e}")
                continue
            for lvl, code, msg in issues:
                print(f"{lvl} {code} {card['axis_card_id']}: {msg}")
            if any(l == "F" for l, _, _ in issues):
                bad += 1
                continue
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            ok += 1
    print(f"converted {ok}, rejected {bad}")
    return bad


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    cmd, args = argv[1], argv[2:]
    if cmd == "build-prompts":
        cmd_build_prompts()
    elif cmd == "convert":
        opts = dict(a.lstrip("-").split("=", 1) for a in args[3:])
        sys.exit(1 if cmd_convert(*args[:3], **opts) else 0)
    elif cmd == "validate":
        opts = dict(a.lstrip("-").split("=", 1) for a in args if a.startswith("--") and "=" in a)
        pos = [a for a in args if not a.startswith("--")]
        personas = None
        if len(pos) > 1:
            personas = {p["persona_id"]: p for p in json.loads(Path(pos[1]).read_text(encoding="utf-8"))}
        packs = json.loads(Path(opts["packs"]).read_text(encoding="utf-8")) if "packs" in opts else None
        sys.exit(1 if validate_file(Path(pos[0]), personas, packs=packs) else 0)
    elif cmd == "gen-values":
        import random
        opts = dict(a.lstrip("-").split("=", 1) for a in args if "=" in a)
        n = int(next((a for a in args if a.isdigit()), 4))
        rng = random.Random(int(opts["seed"])) if "seed" in opts else random.Random()
        personal = [gen_tax_code(rng) for _ in range(n)]
        company = [gen_tax_code(rng, company=True) for _ in range(n)]
        cards = [gen_card_number(rng, scheme="napas" if i % 2 == 0 else rng.choice(["visa", "mastercard"])) for i in range(n)]
        print("Values you may use where a card needs them (do not invent these kinds):")
        print(f"TAX_CODE, personal: {', '.join(personal)}. TAX_CODE, company: {', '.join(company)}.")
        print(f"CARD_NUMBER: {', '.join(cards)}.")
    elif cmd == "selftest":
        ex = ROOT / "examples"
        bad = cmd_convert(ex / "worked_examples.gen.json", ex / "worked_examples.cards.json",
                          ex / "worked_examples.jsonl", stage="seed", model="handwritten")
        personas = {p["persona_id"]: p for p in json.loads((ex / "worked_examples.personas.json").read_text())}
        bad += validate_file(ex / "worked_examples.jsonl", personas)
        import random
        rng = random.Random(1)
        for _ in range(2000):
            a, b, c = gen_tax_code(rng), gen_tax_code(rng, company=True), gen_card_number(rng)
            d = gen_card_number(rng, scheme=rng.choice(["visa", "mastercard", "jcb"]))
            ok = mst_ok(a) and mst_ok(b) and all(luhn_ok(x) and len(x) == 16 and not value_error("CARD_NUMBER", x) for x in (c, d))
            if not ok or any(map(placeholder_like, (a, b, c, d))):
                bad += 1
                print("generator produced an invalid value:", a, b, c, d)
        print("generators: 8000 values checked")
        sys.exit(1 if bad else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
