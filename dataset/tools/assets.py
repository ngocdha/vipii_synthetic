#!/usr/bin/env python3
"""Stage 0 assets for the synthetic Vietnamese PII dataset: personas, value packs, axis cards, batches.

Commands
  check-scenarios                    validate assets/scenarios.json
  personas [--n=2000 --seed=1]       write assets/personas.jsonl (deterministic for a seed)
  seed-plan [--seed=7]               write seed/: cards, assignments, personas, packs, batch messages, report
  sample --n=N --split=train --out=DIR [--seed=S --stage=bulk]
                                     sample N cards for a split with personas, packs and a coverage report
  batches DIR [--exemplars=FILE.json --per-request=3]
                                     write bulk user messages for the cards in DIR (DIR/messages.jsonl)
  selftest                           generate a small bank and plan in memory and check every invariant

Inputs live in assets/: names.json, gazetteer.json, occupations.json, scenarios.json, sampling.json.
Every generated identifier is checked with the validators in vipii.py before it is used.
"""
from __future__ import annotations

import collections
import datetime as dt
import hashlib
import itertools
import json
import os
import random
import re
import subprocess
import sys
from pathlib import Path

import vipii as V

ROOT = V.ROOT
A = ROOT / "assets"
load = lambda name: json.loads((A / name).read_text(encoding="utf-8"))
CFG, NAMES, GAZ, OCC = load("sampling.json"), load("names.json"), load("gazetteer.json"), load("occupations.json")
YEAR = CFG["reference_year"]
AXES = ["fmt", "domain", "register", "diacritics", "casing", "num_fmt", "ctx_kw", "code_switch", "density", "length"]
FORMS_EXTRA = list(CFG["form_extra"])
NUMERIC = {"PHONE", "NATIONAL_ID", "OLD_NATIONAL_ID", "TAX_CODE", "BANK_ACCOUNT", "CARD_NUMBER", "SOCIAL_INSURANCE",
           "HEALTH_INSURANCE", "DRIVER_LICENSE", "PASSPORT"}
FORMATTABLE = NUMERIC - {"PASSPORT", "HEALTH_INSURANCE"}  # digit strings people write with dots, spaces or dashes
PERSON_KEYS = ("PHONE", "NATIONAL_ID", "OLD_NATIONAL_ID", "DATE_OF_BIRTH", "BANK_ACCOUNT", "CARD_NUMBER", "TAX_CODE", "PASSPORT",
               "LICENSE_PLATE", "SOCIAL_INSURANCE", "HEALTH_INSURANCE", "DRIVER_LICENSE", "EMAIL", "USERNAME", "IP_ADDRESS", "DEVICE_ID")
MINOR_LACKS = ("TAX_CODE", "LICENSE_PLATE", "CARD_NUMBER", "CARD_NUMBER_INTL", "DRIVER_LICENSE")  # under 18
CHILD_LACKS = MINOR_LACKS + ("PHONE", "EMAIL", "BANK_ACCOUNT", "OLD_NATIONAL_ID")  # under 15
FAMILY = ("spouse", "child", "parent", "sibling")
KIN = FAMILY + ("partner",)  # roles a household can fill; "relative" is filled by a grandparent or grandchild
BANK_REL = {"relative": ("grandparent", "grandchild")}
FOREIGN = {k: v for k, v in NAMES["foreign"].items() if not k.startswith("_")}
FOREIGN_LACKS = ("NATIONAL_ID", "OLD_NATIONAL_ID", "SOCIAL_INSURANCE", "HEALTH_INSURANCE", "DRIVER_LICENSE", "LICENSE_PLATE")
FOREIGN_JOBS = [["chuyên gia kỹ thuật", "factory"], ["kỹ sư", "tech"], ["giám đốc dự án", "company"], ["quản lý nhà máy", "factory"],
                ["giáo viên tiếng Anh", "school"], ["lưu học sinh", "university"]]
VIET = "Việt Nam"
TIGHT = ("email", "support_ticket")  # formats whose own overhead leaves little room in a short text
AGE = lambda p: YEAR - p["birth_year"]
FREE_TEXT = {"HEALTH", "FINANCIAL_INFO", "LOCATION", "CRIMINAL_RECORD", "POLITICAL_VIEW", "SEXUAL_ORIENTATION", "BIOMETRIC"}
PLATE_CODES = {"001": ["29", "30", "31", "32", "33", "40"], "079": ["41", "50", "51", "52", "53", "54", "55", "56", "57", "58", "59"],
               "048": ["43"], "031": ["15", "16"], "092": ["65"], "036": ["18"], "038": ["36"], "040": ["37"], "046": ["75"],
               "075": ["39", "60"], "074": ["61"], "056": ["79"], "068": ["49"], "066": ["47"], "089": ["67"], "091": ["68"],
               "022": ["14"], "027": ["99"], "034": ["17"], "080": ["62"], "082": ["63"], "052": ["77"], "049": ["92"],
               "030": ["34"], "025": ["19"], "019": ["20"], "094": ["83"], "014": ["26"], "020": ["12"],
               "042": ["38"], "004": ["11"], "008": ["22"], "010": ["24"], "012": ["25"], "011": ["27"], "045": ["74"],
               "051": ["76"], "086": ["64"], "096": ["69"]}
# Decision 1351/QD-BHXH: (group_code, benefit_level). DN/HC/HS/SV/GD are level 4 (80%); HT is level 3 (95%); CA is level 5 (100%).
BHYT_BY_OCC = {"học sinh": ("HS", 4), "sinh viên": ("SV", 4), "công an": ("CA", 5), "hưu trí": ("HT", 3),
               "giáo viên": ("HC", 4), "giảng viên": ("HC", 4)}
BHYT_BY_KIND = {"company": ("DN", 4), "tech": ("DN", 4), "factory": ("DN", 4), "bank": ("DN", 4), "insurer": ("DN", 4),
                "lawfirm": ("DN", 4), "pharmacy": ("DN", 4), "gov": ("HC", 4), "hospital": ("HC", 4), "school": ("HC", 4),
                "university": ("HC", 4), "self": ("GD", 4), "none": ("GD", 4)}
VALID_2D_PROVINCES = {c[1:] for c in V.PROVINCES}
LEADING_ZERO_BANKS = {"Vietcombank", "BIDV", "Agribank", "OCB", "HDBank"}
CORP_PREFIX_RE = re.compile(
    r"^(?:Công ty\s+(?:TNHH\s+MTV|TNHH|Cổ phần|CP|Luật\s+TNHH|Luật\s+Hợp danh|Bảo hiểm\s+Nhân thọ|CP\s+Bảo hiểm)"
    r"|Văn phòng\s+Luật sư|Tổng đại lý\s+Bảo hiểm)\s+", re.I)
PASSPORT_SAFE_LETTERS = "ABCDEFGHJKLMNPRTVWXYZ"  # excludes I, O, Q, S (ICAO/AU confusion letters)
COMPOUND_SURNAMES = tuple(s[0] for s in NAMES["surnames"] if " " in s[0]) + tuple(
    s[2] for s in NAMES["surnames"] if len(s) > 2 and " " in s[2])
INTL_EMAIL_DOMAINS = [d for d in NAMES["email_domains"] if not d[0].endswith(".vn")]
UNI_BY_CCCD = {
    "001": ["Đại học Bách khoa Hà Nội", "Đại học Sư phạm Hà Nội", "Đại học Thương mại", "Học viện Tài chính"],
    "019": ["Đại học Thái Nguyên"],
    "031": ["Đại học Hải Phòng"],
    "038": ["Đại học Hồng Đức"],
    "040": ["Đại học Vinh"],
    "042": ["Đại học Hà Tĩnh"],
    "046": ["Đại học Huế"],
    "048": ["Đại học Đà Nẵng"],
    "051": ["Đại học Phạm Văn Đồng"],
    "052": ["Đại học Quy Nhơn"],
    "056": ["Đại học Nha Trang"],
    "066": ["Đại học Tây Nguyên"],
    "068": ["Đại học Đà Lạt"],
    "074": ["Đại học Thủ Dầu Một", "Đại học Kinh tế TP.HCM", "Đại học Công nghiệp TP.HCM", "Đại học Tôn Đức Thắng"],
    "075": ["Đại học Đồng Nai"],
    "079": ["Đại học Kinh tế TP.HCM", "Đại học Công nghiệp TP.HCM", "Đại học Tôn Đức Thắng"],
    "089": ["Đại học An Giang"],
    "092": ["Đại học Cần Thơ"],
}
UNI_BY_REGION = {
    "north": UNI_BY_CCCD["001"] + UNI_BY_CCCD["031"] + UNI_BY_CCCD["019"],
    "central": UNI_BY_CCCD["048"] + UNI_BY_CCCD["046"] + UNI_BY_CCCD["040"],
    "south": UNI_BY_CCCD["079"] + UNI_BY_CCCD["092"],
}
FOREIGN_UNI_CCCDS = {"001", "079", "048", "046", "040", "092"}


def surname_of(name):
    for cs in COMPOUND_SURNAMES:
        if name.startswith(cs + " "):
            return cs
    return name.split()[0]


def gen_foreign_passport(rng, pattern, birth_year):
    """Expand a country passport pattern: [XY] choice, YY valid issue year, ? safe letter, 9 digit, else literal."""
    def make():
        out, i = [], 0
        while i < len(pattern):
            if pattern[i] == "[":
                end = pattern.index("]", i)
                out.append(rng.choice(pattern[i + 1:end]))
                i = end + 1
            elif pattern[i:i + 2] == "YY":
                lo = max(YEAR - 9, birth_year)
                out.append(f"{rng.randint(lo, YEAR) % 100:02d}")
                i += 2
            elif pattern[i] == "?":
                out.append(rng.choice(PASSPORT_SAFE_LETTERS))
                i += 1
            elif pattern[i] == "9":
                out.append(rng.choice("0123456789"))
                i += 1
            else:
                out.append(pattern[i])
                i += 1
        return "".join(out)
    return clean(make)


def foreign_passport_ok(nat, val, birth_year):
    """Verify a generated foreign passport matches its country's pattern and valid issue year."""
    pat = FOREIGN[nat]["passport"]
    i = j = 0
    while i < len(pat):
        if pat[i] == "[":
            end = pat.index("]", i)
            if j >= len(val) or val[j] not in pat[i + 1:end]:
                return False
            i, j = end + 1, j + 1
        elif pat[i:i + 2] == "YY":
            if j + 2 > len(val) or not val[j:j + 2].isdigit():
                return False
            yr = 2000 + int(val[j:j + 2])
            if not (max(YEAR - 9, birth_year) <= yr <= YEAR):
                return False
            i, j = i + 2, j + 2
        elif pat[i] == "?":
            if j >= len(val) or val[j] not in PASSPORT_SAFE_LETTERS:
                return False
            i, j = i + 1, j + 1
        elif pat[i] == "9":
            if j >= len(val) or not val[j].isdigit():
                return False
            i, j = i + 1, j + 1
        else:
            if j >= len(val) or val[j] != pat[i]:
                return False
            i, j = i + 1, j + 1
    return j == len(val)


def wchoice(rng, pairs):
    """pairs: [[value, weight, ...], ...] or {value: weight}."""
    items = list(pairs.items()) if isinstance(pairs, dict) else [(p[0], p[1]) for p in pairs]
    return rng.choices([i[0] for i in items], weights=[i[1] for i in items])[0]


def rdigits(rng, n):
    return "".join(rng.choice("0123456789") for _ in range(n))


def clean(make):
    """Call make() until the value does not look like a sample."""
    while True:
        v = make()
        if not V.placeholder_like(V.digits(v)):
            return v


# ---------------------------------------------------------------- value generators
def gen_cccd(rng, province, gender, year):
    c = (0 if year < 2000 else 2) + (1 if gender == "female" else 0)
    return clean(lambda: f"{province}{c}{year % 100:02d}{rdigits(rng, 6)}")


def gen_phone(rng, carrier):
    return clean(lambda: "+84" + rng.choice(V.FORMATS["mobile_prefixes"][carrier])[1:] + rdigits(rng, 7))


def gen_landline(rng, region):
    area = {"north": ["24"], "south": ["28"], "central": ["236", "234", "238"]}[region]
    code = rng.choice(area)
    return clean(lambda: "+84" + code + rng.choice("3367") + rdigits(rng, 9 - len(code)))


def gen_bank_account(rng, bank):
    n = rng.choice(V.FORMATS["bank_account_lengths"].get(bank, [12]))
    head = "0" if bank in LEADING_ZERO_BANKS and rng.random() < 0.25 else rng.choice("123456789")
    return clean(lambda: head + rdigits(rng, n - 1))


def gen_plate(rng, province):
    code = rng.choice(PLATE_CODES.get(province, ["29", "51", "43", "65", "36", "37"]))
    tail = clean(lambda: rdigits(rng, 5))
    if rng.random() < 0.55:  # motorbike
        return f"{code}-{rng.choice('BCDEFGHKLMNPSTUVXYZ')}{rng.choice('123456789')} {tail[:3]}.{tail[3:]}"
    return f"{code}{rng.choice('ABCDEFGHKLM')}-{tail[:3]}.{tail[3:]}"


def gen_imei(rng):
    while True:
        body = rng.choice(["35", "86"]) + rdigits(rng, 12)
        code = next(body + c for c in "0123456789" if V.luhn_ok(body + c))
        if not V.placeholder_like(code):
            return code


def slug(text):
    return re.sub(r"[^a-z0-9]", "", V.fold(text))


def gen_email(rng, name, year, foreign=False):
    parts = [slug(p) for p in name.split()]
    fam, given, mid = parts[0], parts[-1], "".join(p[0] for p in parts[1:-1])
    yy, dd = f"{year % 100:02d}", rdigits(rng, 2)
    if foreign:
        local = rng.choice([f"{fam}.{given}", f"{fam}.{given}{yy}", f"{fam}{given}{yy}",
                            f"{fam[0]}.{given}{dd}", f"{given}.{fam}{yy}", f"{fam}_{given}{dd}"])
        return f"{local}@{wchoice(rng, INTL_EMAIL_DOMAINS)}"
    local = rng.choice([f"{given}{fam}{yy}", f"{given}.{fam}", f"{fam}{mid}{given}{dd}", f"{given}{mid}{fam}{year}",
                        f"{given}.{fam}{dd}", f"{fam}.{given}.{yy}", f"{given}{given[-1]}{yy}", f"{mid}{given}.{fam}"])
    return f"{local}@{wchoice(rng, NAMES['email_domains'])}"


def gen_username(rng, name, year, gender, foreign=False):
    parts = [slug(p) for p in name.split()]
    fam, given = parts[0], parts[-1]
    yy = f"{year % 100:02d}"
    if foreign:
        return rng.choice([f"{fam}_{given}{yy}", f"{fam}.{given}{rdigits(rng, 2)}",
                           f"{fam}{given}{yy}", f"{fam[0]}{given}_{yy}"])
    opts = [f"{given}{fam}_{yy}", f"{given}.{fam}{rdigits(rng, 2)}", f"{given}{yy}{rdigits(rng, 2)}", f"{fam}{given}.{year}",
            f"be{given}{yy}", f"{given}_{rng.choice(['hn', 'sg', 'dn', 'vn'])}{yy}", f"{given}{'xinh' if gender == 'female' else 'pro'}{rdigits(rng, 3)}"]
    return rng.choice(opts)


OTHER_ID = {
    "telecom": [("mã thuê bao", lambda r: r.choice(["HNI", "HCM", "DNG", "HPG", "CTO"]) + rdigits(r, 9)), ("mã khách hàng", lambda r: "KH" + rdigits(r, 9))],
    "banking": [("số CIF", lambda r: rdigits(r, 9)), ("mã khách hàng", lambda r: "CIF" + rdigits(r, 8))],
    "ecommerce": [("mã khách hàng", lambda r: "KH" + rdigits(r, 8)), ("mã thành viên", lambda r: "VIP" + rdigits(r, 7))],
    "healthcare": [("mã bệnh nhân", lambda r: "BN" + rdigits(r, 8)), ("số hồ sơ bệnh án", lambda r: rdigits(r, 2) + "/" + rdigits(r, 6))],
    "hr": [("mã nhân viên", lambda r: "NV" + rdigits(r, 5)), ("mã nhân viên", lambda r: r.choice(["HR", "EMP"]) + "-" + rdigits(r, 5))],
    "education": [("mã sinh viên", lambda r: str(r.randint(18, 25)) + rdigits(r, 6)), ("mã học sinh", lambda r: "HS" + rdigits(r, 8))],
    "gov": [("mã định danh điện tử", lambda r: rdigits(r, 10)), ("mã hồ sơ cư trú", lambda r: "CT" + rdigits(r, 9))],
    "realestate_utilities": [("mã khách hàng EVN", lambda r: "P" + r.choice("ABCDEHK") + rdigits(r, 11)), ("mã danh bộ nước", lambda r: rdigits(r, 11))],
    "insurance": [("mã khách hàng", lambda r: "BH" + rdigits(r, 9)), ("mã bên mua bảo hiểm", lambda r: "PH" + rdigits(r, 8))],
    "legal": [("mã khách hàng", lambda r: "KH-" + rdigits(r, 6)), ("số thẻ luật sư", lambda r: rdigits(r, 5) + "/LS")],
    "general_llm": [("mã khách hàng", lambda r: "KH" + rdigits(r, 8)), ("mã nhân viên", lambda r: "NV" + rdigits(r, 5))],
}


# ---------------------------------------------------------------- names, addresses, personas
def pick_family(rng, region, avoid=()):
    """A family name by frequency, in its southern spelling outside the north, free of the tokens in avoid."""
    while True:
        row = rng.choices(NAMES["surnames"], weights=[s[1] for s in NAMES["surnames"]])[0]
        family = row[2] if len(row) > 2 and region != "north" and rng.random() < 0.85 else row[0]
        if not set(family.split()) & set(avoid):
            return family


def gen_name(rng, gender, year, region, given=None, family=None, avoid=()):
    family = family or pick_family(rng, region, tuple(avoid) + ((given,) if given else ()))
    fam_tokens = set(family.split())
    if given is None or given in fam_tokens:
        given = rng.choice([g for g in NAMES["given"][gender] if g not in fam_tokens])
    mids = NAMES["middle"][gender]
    p_classic = 0.75 if year < 1975 else 0.5 if year < 1995 else 0.2
    avoid = fam_tokens | {given}
    modern_ok = [m for m in mids["modern"] if m not in avoid]
    classic = mids["classic"][0]
    r = rng.random()
    if r < 0.04:
        middle = []
    elif classic not in avoid and rng.random() < p_classic:
        middle = [classic]
    else:
        middle = [rng.choice(modern_ok)]
    if year >= 1990 and r > 0.82:  # four-syllable names are common for younger people
        base = middle or ([classic] if classic not in avoid else [rng.choice(modern_ok)])
        extra = rng.choice([m for m in modern_ok if m not in base])
        middle = base[:1] + [extra]
    return " ".join([family, *middle, given]), family


def gen_address(rng, area):
    n, st = rng.randint(1, 320), (rng.choice(area["streets"]) if area["streets"] else None)
    style = area["style"]
    if style == "rural":
        ham = rng.choice(area["hamlets"])
        house = ham if rng.random() < 0.6 else f"số nhà {rng.randint(1, 90)}, {ham}"
    elif style == "hn":
        house = rng.choice([f"số {n} ngõ {rng.randint(2, 280)} {st}", f"số {n} ngách {rng.randint(2, 99)}/{rng.randint(2, 40)} phố {st}",
                            f"số {n} phố {st}", f"P.{rng.randint(2, 25)}{rng.randint(1, 12):02d} tòa {rng.choice('ABCD')}{rng.randint(1, 6)}, số {n} {st}"])
    elif style == "hcm":
        house = rng.choice([f"{n}/{rng.randint(2, 60)} {st}", f"{n}/{rng.randint(2, 40)}/{rng.randint(1, 20)} {st}", f"{n} {st}",
                            f"{n} hẻm {rng.randint(10, 400)} {st}", f"{n} đường {st}"])
    elif style == "central":
        house = rng.choice([f"K{rng.randint(10, 400)}/{rng.randint(2, 60)} {st}", f"{n} {st}", f"kiệt {rng.randint(10, 300)}, {n} {st}"])
    else:
        house = rng.choice([f"{n} {st}", f"số {n} đường {st}", f"tổ {rng.randint(1, 30)}, {n} {st}"])
    ward_new = rng.choice(area["wards_new"])
    merges = area.get("ward_merges", {})
    matched_old = [wo for wo, wn in merges.items() if wn == ward_new]
    ward_old = rng.choice(matched_old) if matched_old else rng.choice(area["wards_old"])
    pre = f"{house}, {ward_old}, {area['district_old']}, {area['province_old']}"
    post = f"{house}, {ward_new}, {area['province_new']}"
    return pre, post


def gen_employer(rng, kind, area):
    o = OCC
    if kind in ("company",):
        return f"{rng.choice(o['company_forms'])} {rng.choice(o['company_sectors'])} {rng.choice(o['company_names'])}"
    if kind == "factory":
        return f"{rng.choice(o['company_forms'])} {rng.choice(o['factory_names'])}"
    table = {"tech": "tech_names", "bank": "banks", "hospital": "hospitals", "pharmacy": "pharmacies", "school": "schools",
             "university": "universities", "lawfirm": "lawfirms", "insurer": "insurers", "gov": "gov"}
    if kind in table:
        name = rng.choice(o[table[kind]])
        prov = area["province_new"]
        ward = rng.choice(area["wards_new"])
        if kind == "bank":
            place = re.sub(r"^(quận|huyện|thành phố|thị xã)\s+", "", area["district_old"])
            return f"Ngân hàng {name}, chi nhánh {'Quận ' + place if place.isdigit() else place}"
        if kind == "gov":
            if name in ("UBND phường", "UBND xã"):
                return f"UBND {ward}"
            if name == "Sở Tư pháp":
                return f"Sở Tư pháp {prov}"
            if name == "Thuế tỉnh/TP":
                return f"Thuế {prov}"
            if name == "Thuế cơ sở":
                return f"Thuế cơ sở {rng.randint(1, 12)} {prov}"
            if name == "Bảo hiểm xã hội tỉnh/TP":
                return f"Bảo hiểm xã hội {prov}"
            if name == "Bảo hiểm xã hội cơ sở":
                return f"Bảo hiểm xã hội cơ sở {ward.split(' ', 1)[-1]}"
            if name == "Trung tâm Phục vụ hành chính công":
                return f"Trung tâm Phục vụ hành chính công {prov}"
        if kind == "hospital":
            pool = o["hospitals"] if area["province_new"] == "TP. Hồ Chí Minh" else [
                h for h in o["hospitals"] if "Thủ Đức" not in h]
            name = rng.choice(pool)
            if name == "Trung tâm Y tế phường":
                return f"Trung tâm Y tế {ward}"
            if name == "Bệnh viện Đa khoa tỉnh":
                return f"Bệnh viện Đa khoa {prov}"
            return name
        if kind == "university":
            return rng.choice(UNI_BY_CCCD.get(area["cccd"]) or UNI_BY_REGION[area["region"]])
        return name
    return ""


def gen_persona(rng, idx, used, split, given=None, gender=None, year=None, family=None, area=None, addr=None,
                marital=None, ethnicity=None, religion=None, avoid=(), foreign=None, name=None):
    """One person. Everything not passed in is drawn at random; a household passes in what its members share."""
    area_fixed = area is not None
    gender = gender or rng.choice(["male", "female"])
    if year is None:  # an adult: the occupation decides the age
        occ = rng.choice([o for o in OCC["occupations"] if o[3] >= 18])
        year = YEAR - rng.randint(max(18, occ[2]), occ[3])
    else:
        age = YEAR - year
        occ = ["", "none"] if age < 6 else ["học sinh", "school"] if age < 15 else \
            rng.choice([o for o in OCC["occupations"] if o[2] <= age <= o[3]] or [["hưu trí", "none"]])
    age = YEAR - year
    if foreign:  # a foreigner in Vietnam: a passport name, a local phone and bank, no citizen documents
        occ = rng.choice(FOREIGN_JOBS[-1:] if age < 25 else FOREIGN_JOBS[:-1])
        family, ethnicity = name.split()[0], ""
        if area is None:
            urban = [a for a in GAZ["areas"] if a["style"] != "rural"]
            if occ[1] == "university":
                area = rng.choice([a for a in urban if a["cccd"] in FOREIGN_UNI_CCCDS])
            else:
                non_rural_w = {k: v for k, v in GAZ["weights"].items() if k != "rural"}
                style = wchoice(rng, non_rural_w)
                area = rng.choice([a for a in urban if a["style"] == style] or urban)
    else:
        if area is None:
            if occ[1] == "university":
                area = rng.choice([a for a in GAZ["areas"] if a["cccd"] in UNI_BY_CCCD and a["style"] != "rural"])
            else:
                area = rng.choice([a for a in GAZ["areas"] if a["style"] == wchoice(rng, GAZ["weights"])] or GAZ["areas"])
        elif area_fixed and occ[0] == "giảng viên" and area["cccd"] not in UNI_BY_CCCD:
            occ = ["giáo viên", "school", 23, 60]
        name, family = gen_name(rng, gender, year, area["region"], given, family, avoid)
    province = area["cccd"] if rng.random() < 0.7 else rng.choice(sorted(V.PROVINCES))
    carrier = wchoice(rng, {"viettel": 50, "vinaphone": 20, "mobifone": 20, "vietnamobile": 4, "gmobile": 1, "itel": 3, "wintel": 2})
    bank = rng.choice(OCC["banks"])
    pre, post = addr or gen_address(rng, area)
    employer = gen_employer(rng, occ[1], area)
    if occ[0] == "học sinh":  # the school level follows the pupil's age
        level = "Tiểu học" if age <= 10 else "THCS" if age <= 14 else "THPT"
        employer = rng.choice([x for x in OCC["schools"] if level in x] or OCC["schools"])
    if ethnicity is None:  # by family name where it marks a group, else by national weight, within the region's groups
        local = NAMES["region_ethnicity"][area["region"]]
        ethnicity = NAMES["ethnic_surnames"].get(family) if rng.random() < 0.7 else None
        ethnicity = ethnicity if ethnicity in local else wchoice(rng, [e for e in NAMES["ethnicity"] if e[0] in local])
    if religion is None:
        religion = wchoice(rng, [r for r in NAMES["religion"] if area["region"] == "south" or r[0] not in NAMES["south_only_religions"]])

    def unique(make):
        while True:
            v = make()
            if v not in used:
                used.add(v)
                return v

    dob = dt.date(year, rng.randint(1, 12), rng.randint(1, 28)).isoformat()
    intl = wchoice(rng, {"visa": 60, "mastercard": 35, "jcb": 5})
    bhxh_prov = area["cccd"][1:] if rng.random() < 0.8 else province[1:]
    bhyt_grp, bhyt_lvl = ("TE", 1) if age < 6 else BHYT_BY_OCC.get(occ[0], BHYT_BY_KIND[occ[1]])
    bhyt_head = f"{bhyt_lvl}{area['cccd'][1:]}"

    def gen_bhxh():
        while True:
            v = bhxh_prov + rdigits(rng, 8)
            if not V.placeholder_like(v) and not V.placeholder_like(bhyt_head + v):
                return v

    bhxh = unique(gen_bhxh)

    def gen_passport():
        if foreign:
            return gen_foreign_passport(rng, FOREIGN[foreign]["passport"], year)
        pfx = rng.choice("BCEP")
        return pfx + clean(lambda: rdigits(rng, 8 if pfx == "E" else 7))

    values = {
        "PHONE": unique(lambda: gen_phone(rng, carrier)),
        "NATIONAL_ID": unique(lambda: gen_cccd(rng, province, gender, year)),
        "DATE_OF_BIRTH": dob,
        "BANK_ACCOUNT": unique(lambda: gen_bank_account(rng, bank)),
        "CARD_NUMBER": unique(lambda: V.gen_card_number(rng, bank)),
        "CARD_NUMBER_INTL": unique(lambda: V.gen_card_number(rng, scheme=intl)),
        "TAX_CODE": unique(lambda: V.gen_tax_code(rng)),
        "PASSPORT": unique(gen_passport),
        "LICENSE_PLATE": unique(lambda: gen_plate(rng, area["cccd"])),
        "SOCIAL_INSURANCE": bhxh,
        "HEALTH_INSURANCE": f"{bhyt_grp}{bhyt_lvl}{area['cccd'][1:]}{bhxh}",
        "EMAIL": unique(lambda: gen_email(rng, name, year, foreign=bool(foreign))),
        "USERNAME": unique(lambda: gen_username(rng, name, year, gender, foreign=bool(foreign))),
        "IP_ADDRESS": f"{rng.choice([14, 27, 42, 113, 115, 116, 118, 123, 171, 222])}.{rng.randint(1, 254)}.{rng.randint(0, 254)}.{rng.randint(2, 253)}",
        "DEVICE_ID": unique(lambda: gen_imei(rng)),
    }
    if year <= 2000:
        values["OLD_NATIONAL_ID"] = unique(lambda: clean(lambda: f"{rng.randint(1, 38):02d}" + rdigits(rng, 7)))
    if age >= 18:  # adults only: licence, plate, card and tax code
        issued = rng.randint(max(year + 18, 2012), YEAR)
        values["DRIVER_LICENSE"] = unique(lambda: clean(lambda: f"{area['cccd'][1:]}{(0 if year < 2000 else 2) + (gender == 'female')}"
                                                        f"{issued % 100:02d}{rdigits(rng, 7)}"))
    drop = MINOR_LACKS if age < 18 else ()
    if age < 15:  # a child has no phone, e-mail or account; from 10 a device and a login
        drop = CHILD_LACKS if age >= 10 else CHILD_LACKS + ("USERNAME", "IP_ADDRESS", "DEVICE_ID")
        if rng.random() < 0.7:
            drop += ("PASSPORT",)
        carrier = bank = ""
    if foreign:
        drop = FOREIGN_LACKS + ("CARD_NUMBER_INTL",) + (("TAX_CODE",) if occ[0] == "lưu học sinh" else ())  # their one card is the international one
        values["CARD_NUMBER"] = values["CARD_NUMBER_INTL"]
        province = ""
    for k in drop:
        values.pop(k, None)
    org = None
    if employer and occ[1] in ("company", "tech", "factory", "lawfirm", "insurer"):
        o_area = rng.choice([a for a in GAZ["areas"] if a["region"] == area["region"] and a["style"] != "rural"])
        o_pre, o_post = gen_address(rng, o_area)
        dom = slug(CORP_PREFIX_RE.sub("", employer))[:18] or "congty"
        org = {"name": employer, "TAX_CODE": unique(lambda: V.gen_tax_code(rng, company=True)),
               "PHONE": unique(lambda: gen_landline(rng, o_area["region"])), "addr_pre": o_pre, "addr_post": o_post}
        values["WORK_EMAIL"] = f"{V.fold(name).split()[-1]}.{''.join(p[0] for p in V.fold(name).split()[:-1])}@{dom}.{rng.choice(['vn', 'com.vn'])}"
    return {"persona_id": f"p-{idx:05d}", "split": split, "household": None, "relations": [],
            "name": name, "gender": gender, "birth_year": year, "nationality": foreign or VIET,
            "birth_province_code": province, "carrier": carrier, "bank": bank, "intl_card": intl if age >= 18 else "",
            "occupation": occ[0], "employer": employer,
            "employer_kind": occ[1], "ethnicity": ethnicity, "religion": religion,
            "marital_status": marital or ("Độc thân" if age < 22 else wchoice(rng, NAMES["marital_status"])),
            "addr_pre": pre, "addr_post": post, "region": area["region"],
            "values": values, "org": org}


def gen_household(rng, idx, used, split, hid, focus=None, room=9):
    """One household: a single adult, a couple, a family with children, a single parent, or an adult with
    an elderly parent. Members share the split, and where they live together the address. `focus` asks
    for one member with a given name, gender and age (the people name-collision scenarios need)."""
    area = rng.choice([a for a in GAZ["areas"] if a["style"] == wchoice(rng, GAZ["weights"])] or GAZ["areas"])
    addr = gen_address(rng, area)
    f_age = rng.randint(*focus["age"]) if focus else None
    kinds = {k: w for k, w in CFG["households"].items() if not k.startswith("_")}
    if room < 6:
        kinds = {"single": 1}
    elif focus and f_age < 18:
        kinds = {"family": 8, "three_gen": 1, "single_parent": 2}
    elif focus:
        ok = {"single": True, "couple": f_age >= 22, "partners": f_age >= 20, "family": 24 <= f_age <= 62, "three_gen": 24 <= f_age <= 62,
              "single_parent": 24 <= f_age <= 62, "elder": 28 <= f_age <= 55}
        kinds = {k: w for k, w in kinds.items() if ok[k]}
    kind = wchoice(rng, kinds)
    members = []

    def add(**kw):
        p = gen_persona(rng, idx + len(members), used, split, area=area, **kw)
        p["household"] = hid
        members.append(p)
        return p

    def link(a, b, a_is, b_is):  # to a, b is b_is; to b, a is a_is
        a["relations"].append({"persona_id": b["persona_id"], "relation": b_is})
        b["relations"].append({"persona_id": a["persona_id"], "relation": a_is})

    other = {"male": "female", "female": "male"}
    spec = {"given": focus["given"], "gender": focus["gender"]} if focus else {}
    child_focus = focus if focus and f_age < 18 else None
    head_spec = {} if child_focus or not focus else {**spec, "year": YEAR - f_age}
    gap = lambda: rng.randint(-2, 7)  # husband's age minus wife's

    def children(mother_age, father, mother):
        n = min(wchoice(rng, {1: 45, 2: 45, 3: 10}), room - len(members) - (kind == "three_gen"))
        lo, hi = max(1, mother_age - 38), mother_age - 20
        teen = lo <= 17 and hi >= 15  # upper-secondary pupils are in demand, so they get extra weight
        ages = [rng.randint(max(lo, 15), min(hi, 17)) if teen and rng.random() < 0.22 else rng.randint(lo, hi) for _ in range(n)]
        if child_focus:
            ages[0] = f_age
        fam = surname_of(father["name"]) if father else None
        kids = []
        for i, a in enumerate(ages):
            first = child_focus and i == 0
            parent = father or mother
            family = fam or (pick_family(rng, area["region"], (spec.get("given"),) if first else ()) if rng.random() < 0.85 else surname_of(mother["name"]))
            if first and spec["given"] in family.split():
                family = pick_family(rng, area["region"], (spec["given"],))
            kid = add(year=YEAR - a, family=family, addr=addr if a < 25 else None, ethnicity=parent["ethnicity"],
                      religion=parent["religion"] if rng.random() < 0.85 else None, **(spec if first else {}))
            for par in (father, mother):
                if par:
                    link(par, kid, "parent", "child")
            for sib in kids:
                link(sib, kid, "sibling", "sibling")
            kids.append(kid)
        return kids

    if kind == "single":
        add(addr=addr, **head_spec)
    elif kind == "partners":  # a same-sex couple: not a marriage in Vietnamese law, so both stay single on paper
        head = add(addr=addr, marital="Độc thân", **(head_spec or {"year": YEAR - rng.randint(20, 60)}))
        mate = add(addr=addr, gender=head["gender"], year=YEAR - max(20, AGE(head) + rng.randint(-6, 6)), marital="Độc thân")
        link(head, mate, "partner", "partner")
    elif kind in ("couple", "family", "three_gen"):
        if child_focus:
            m_age = f_age + rng.randint(20, 38)
            mother = add(addr=addr, gender="female", year=YEAR - m_age, marital="Đã kết hôn")
            father = add(addr=addr, gender="male", year=YEAR - max(21, min(88, m_age + gap())), marital="Đã kết hôn",
                         religion=mother["religion"] if rng.random() < 0.8 else None, avoid=(spec["given"],))
        else:
            lo = 22 if kind == "couple" else 24
            head = add(addr=addr, marital="Đã kết hôn", **(head_spec or {"year": YEAR - rng.randint(lo, 72 if kind == "couple" else 58 if kind == "three_gen" else 62)}))
            h_age = YEAR - head["birth_year"]
            s_age = max(21, min(88, h_age - gap() if head["gender"] == "male" else h_age + gap()))
            spouse = add(addr=addr, gender=other[head["gender"]], year=YEAR - s_age, marital="Đã kết hôn",
                         religion=head["religion"] if rng.random() < 0.8 else None)
            father, mother = (head, spouse) if head["gender"] == "male" else (spouse, head)
        link(father, mother, "spouse", "spouse")
        if kind != "couple":
            kids = children(YEAR - mother["birth_year"], father, mother)
        if kind == "three_gen":  # one grandparent lives with the family
            via = father if rng.random() < 0.7 else mother
            g = wchoice(rng, {"female": 60, "male": 40})
            elder = add(addr=addr, gender=g, year=YEAR - min(92, AGE(via) + rng.randint(20, 32)),
                        family=surname_of(via["name"]) if g == "male" else None, marital=wchoice(rng, {"Góa": 65, "Đã kết hôn": 35}),
                        ethnicity=via["ethnicity"], religion=via["religion"] if rng.random() < 0.85 else None)
            link(elder, via, "parent", "child")
            for kid in kids:
                link(elder, kid, "grandparent", "grandchild")
    elif kind == "single_parent":
        status = wchoice(rng, {"Ly hôn": 55, "Góa": 25, "Độc thân": 20})
        if child_focus:
            parent = add(addr=addr, gender=wchoice(rng, {"female": 75, "male": 25}), year=YEAR - (f_age + rng.randint(20, 38)),
                         marital=status, avoid=(spec["given"],))
        else:
            parent = add(addr=addr, marital=status, **(head_spec or {"gender": wchoice(rng, {"female": 75, "male": 25}),
                                                                      "year": YEAR - rng.randint(24, 62)}))
        male = parent["gender"] == "male"
        children(YEAR - parent["birth_year"], parent if male else None, None if male else parent)
    else:  # elder: an adult and one or both elderly parents
        head = add(addr=addr, **(head_spec or {"year": YEAR - rng.randint(28, 55)}))
        home = addr if rng.random() < 0.6 else gen_address(rng, area)
        both = rng.random() < 0.45
        elders = []
        for g in (["male", "female"] if both else [rng.choice(["male", "female"])]):
            age = min(90, AGE(head) + rng.randint(20, 35)) if not elders else max(AGE(head) + 18, min(90, AGE(elders[0]) - gap()))
            elders.append(add(addr=home, gender=g, year=YEAR - age, family=surname_of(head["name"]) if g == "male" else None,
                              marital="Đã kết hôn" if both else wchoice(rng, {"Góa": 60, "Đã kết hôn": 40}),
                              ethnicity=head["ethnicity"] if g == "male" else None,
                              religion=head["religion"] if rng.random() < 0.85 else None))
            link(elders[-1], head, "parent", "child")
        if both:
            link(elders[0], elders[1], "spouse", "spouse")
    return members


def collision_targets():
    """(given name, gender, age range) of the person each name-collision scenario needs, plus one adult
    per collision name that no scenario uses yet."""
    gender_of = {g: gender for gender in ("male", "female") for g in NAMES["collision"][gender]}
    out = []
    for sc in load_scenarios():
        c, r = sc.get("collision"), sc.get("role")
        if c and r:
            out.append((c["given"], r["persona"]["gender"] or gender_of[c["given"]], tuple(r["persona"]["age"])))
    out += [(g, gender_of[g], (18, 70)) for g in sorted(set(gender_of) - {t[0] for t in out})]
    return sorted(set(out))


def build_bank(n, seed):
    """Deterministic persona bank, built household by household. Every second household holds a person
    with a collision name, of the gender and age one collision scenario calls for, until each such
    person exists in dev, test, test_ood and twice in train. A bank of 2,000 is large enough for that;
    a smaller one fills the small splits first."""
    rng, used, bank = random.Random(seed), set(), []
    targets = collision_targets()
    cycle = ["dev", "test", "test_ood", "train", "train"]
    for i, (nat, split) in enumerate((nat, split) for split in cycle for nat in sorted(FOREIGN)):  # one of each nationality per split
        gender = ("male", "female")[(i + i // len(FOREIGN)) % 2]
        taken = {p["name"] for p in bank}
        name = rng.choice([x for x in FOREIGN[nat][gender] if x not in taken])
        age = rng.randint(19, 24) if nat == "Lào" else rng.randint(26, 58)
        p = gen_persona(rng, len(bank) + 1, used, split, gender=gender, year=YEAR - age, foreign=nat, name=name,
                        marital=wchoice(rng, NAMES["marital_status"]))
        p["household"] = f"h-f{i + 1:04d}"
        bank.append(p)
    h = k = 0
    while len(bank) < n:
        h += 1
        focus, room = None, n - len(bank)
        if h % 2 == 0 and k < len(targets) * len(cycle):
            given, gender, age = targets[k % len(targets)]
            split = cycle[(k // len(targets)) % len(cycle)]
            k += 1
            focus = {"given": given, "gender": gender, "age": age if room >= 6 else (max(18, age[0]), max(18, age[1]))}
        else:
            split = wchoice(random.Random(f"split-{seed}-{h}"), CFG["persona_splits"])
        bank += gen_household(rng, len(bank) + 1, used, split, f"h-{h:05d}", focus, room)
    return bank


def check_persona(p):
    """Every structured value must pass the validator that will later judge the records."""
    errs = []
    for label, val in p["values"].items():
        label = {"WORK_EMAIL": "EMAIL", "CARD_NUMBER_INTL": "CARD_NUMBER"}.get(label, label)
        norm = V.auto_normalize(label, val) or val
        err = V.value_error(label, norm) if label not in ("USERNAME", "DEVICE_ID") else None
        if err or (label in NUMERIC and V.placeholder_like(V.digits(norm))):
            errs.append(f"{p['persona_id']} {label} {val}: {err or 'placeholder-like'}")
    if len(p["name"].split()) != len(set(p["name"].split())):
        errs.append(f"{p['persona_id']}: repeated syllable in name {p['name']!r}")
    if p["nationality"] != VIET:
        if set(p["values"]) & set(FOREIGN_LACKS) or not {"PASSPORT", "PHONE", "DATE_OF_BIRTH"} <= set(p["values"]):
            errs.append(f"{p['persona_id']}: identifiers do not fit a foreigner")
        if not foreign_passport_ok(p["nationality"], p["values"]["PASSPORT"], p["birth_year"]):
            errs.append(f"{p['persona_id']}: foreign passport {p['values']['PASSPORT']} invalid for {p['nationality']}")
        if p["values"]["EMAIL"].endswith(".vn"):
            errs.append(f"{p['persona_id']}: foreigner email {p['values']['EMAIL']} uses .vn domain")
        return errs
    bhxh = p["values"]["SOCIAL_INSURANCE"]
    if bhxh[:2] not in VALID_2D_PROVINCES:
        errs.append(f"{p['persona_id']}: BHXH {bhxh} has invalid province prefix")
    bhyt = p["values"]["HEALTH_INSURANCE"]
    exp_grp, exp_lvl = ("TE", 1) if AGE(p) < 6 else BHYT_BY_OCC.get(p["occupation"], BHYT_BY_KIND[p["employer_kind"]])
    if bhyt[:3] != f"{exp_grp}{exp_lvl}" or bhyt[3:5] not in VALID_2D_PROVINCES:
        errs.append(f"{p['persona_id']}: BHYT {bhyt} invalid for {p['occupation']}")
    pp = p["values"].get("PASSPORT", "B0000000")
    if (pp[0] == "E" and len(pp) != 9) or (pp[0] != "E" and len(pp) != 8):
        errs.append(f"{p['persona_id']}: passport {pp} wrong length for prefix {pp[0]}")
    if "OLD_NATIONAL_ID" in p["values"] and not (1 <= int(p["values"]["OLD_NATIONAL_ID"][:2]) <= 38):
        errs.append(f"{p['persona_id']}: CMND {p['values']['OLD_NATIONAL_ID']} prefix outside 01-38")
    m = V.persona_mismatch("NATIONAL_ID", p["values"]["NATIONAL_ID"], p)
    if m:
        errs.append(f"{p['persona_id']}: {m}")
    if p["org"] and not (V.mst_ok(p["org"]["TAX_CODE"]) and V.norm_phone(p["org"]["PHONE"])):
        errs.append(f"{p['persona_id']}: org identifiers invalid")
    age, have = AGE(p), set(p["values"])
    lacks = set(CHILD_LACKS if age < 15 else MINOR_LACKS if age < 18 else ())
    if have & lacks or (age >= 18 and not set(MINOR_LACKS) <= have) or (age >= 15 and not {"PHONE", "EMAIL", "BANK_ACCOUNT"} <= have):
        errs.append(f"{p['persona_id']}: identifiers do not match age {age}")
    if age < 18 and not any(r["relation"] == "parent" for r in p["relations"]):
        errs.append(f"{p['persona_id']}: a minor without a parent")
    return errs


def check_households(bank):
    """Relations are mutual and plausible, and nobody is related across splits."""
    errs, by_id = [], {p["persona_id"]: p for p in bank}
    back = {"spouse": "spouse", "sibling": "sibling", "child": "parent", "parent": "child", "partner": "partner",
            "grandparent": "grandchild", "grandchild": "grandparent"}
    for p in bank:
        for r in p["relations"]:
            q, rel, tag = by_id[r["persona_id"]], r["relation"], f"{p['persona_id']} -> {r['persona_id']} ({r['relation']})"
            if q["split"] != p["split"] or q["household"] != p["household"]:
                errs.append(f"{tag}: relatives in different splits or households")
            if not any(x["persona_id"] == p["persona_id"] and x["relation"] == back[rel] for x in q["relations"]):
                errs.append(f"{tag}: relation is not mutual")
            if rel == "spouse" and (q["gender"] == p["gender"] or {p["marital_status"], q["marital_status"]} != {"Đã kết hôn"}
                                    or q["addr_post"] != p["addr_post"] or min(AGE(p), AGE(q)) < 18):
                errs.append(f"{tag}: implausible spouses")
            if rel == "partner" and (q["gender"] != p["gender"] or q["addr_post"] != p["addr_post"] or min(AGE(p), AGE(q)) < 18):
                errs.append(f"{tag}: implausible partners")
            if rel == "grandchild" and AGE(p) - AGE(q) < 36:
                errs.append(f"{tag}: grandparent less than 36 years older")
            if rel == "child":
                if AGE(p) - AGE(q) < 18:
                    errs.append(f"{tag}: parent less than 18 years older")
                if p["gender"] == "male" and surname_of(q["name"]) != surname_of(p["name"]):
                    errs.append(f"{tag}: child does not carry the father's family name")
                if AGE(q) < 18 and q["addr_post"] != p["addr_post"]:
                    errs.append(f"{tag}: a minor living apart from the parent")
    names = {(p["name"].split()[-1], p["split"]) for p in bank}
    for g in (NAMES["collision"]["male"] + NAMES["collision"]["female"]) if len(bank) >= 2000 else []:
        for split in CFG["persona_splits"]:
            if (g, split) not in names:
                errs.append(f"collision name {g} missing from split {split}")
    return errs


def public_persona(p, card=None):
    """What the generator is shown. Job and employer appear only when the card asks for them, so that a
    scenario about, say, a student is not contradicted by an unrelated occupation."""
    keys = ["persona_id", "name", "gender", "birth_year", "birth_province_code", "carrier", "bank"]
    if p["nationality"] != VIET:
        keys.insert(3, "nationality")
    if card is None or {"JOB_TITLE", "ORGANIZATION"} & set(card["labels_required"]):
        keys += ["occupation", "employer"]
    return {k: p[k] for k in keys if p[k] != ""}


SOFT = {  # attributes the scenario can imply; the persona's own value is used otherwise
    "MARITAL_STATUS": [(r"ép cưới|đăng ký kết hôn|chưa kết hôn|độc thân|mẹ đơn thân", "Độc thân"),
                       (r"sau khi ly hôn|đã ly hôn|vợ cũ|chồng cũ", "Ly hôn"),
                       (r"vợ chồng|ly hôn|người vợ|người chồng|của vợ|của chồng|thai sản|giấy chứng nhận kết hôn", "Đã kết hôn")],
    "RELIGION": [(r"chùa|pháp danh|phật tử|tăng ni", "Phật giáo"), (r"giáo xứ|linh mục|nhà thờ|giáo dân|nhà dòng", "Công giáo")],
}
ROW_FMTS = {"table_csv": 2, "code": 2, "json": 1, "log": 1}  # formats where more rows about more people are natural


def role_hint(sc, card=None):
    """(age range, gender, employer kind) the persona needs, from the scenario's role tag and the card."""
    role = sc.get("role")
    if not role:
        return (18, 95), None, None
    age, gender = tuple(role["persona"]["age"]), role["persona"]["gender"]
    if card and (card["register"] == "teencode_heavy" or card["ctx_kw"] == "teencode") and age[0] <= 32:
        age = (age[0], min(age[1], 32))  # teencode is written by the young
    t = sc["text"].lower()
    kind = "school" if 6 <= age[0] and age[1] <= 18 else "university" if "sinh viên" in t and age[1] <= 26 else \
        "none" if re.search(r"hưu trí|lương hưu", t) else None
    return age, gender, kind


# ---------------------------------------------------------------- scenarios
def load_scenarios():
    return json.loads((A / "scenarios.json").read_text(encoding="utf-8"))["scenarios"]


def check_scenarios(scs):
    rec = json.loads((ROOT / "schema" / "record.schema.json").read_text(encoding="utf-8"))
    fmts = set(rec["properties"]["axes"]["properties"]["fmt"]["enum"])
    doms = set(rec["properties"]["axes"]["properties"]["domain"]["enum"])
    kinds = set(rec["properties"]["negatives"]["items"]["properties"]["kind"]["enum"])
    col = set(NAMES["collision"]["male"]) | set(NAMES["collision"]["female"])
    errs, seen = [], set()
    for s in scs:
        t = s["text"]
        if s["id"] in seen or t in seen:
            errs.append(f"{s['id']}: duplicate")
        seen |= {s["id"], t}
        if s["domain"] not in doms or set(s["fmts"]) - fmts or set(s["labels"]) - V.LABELS or set(s["negatives"]) - kinds:
            errs.append(f"{s['id']}: unknown domain, fmt, label or look-alike kind")
        role = s.get("role")
        span = lambda a: isinstance(a, list) and len(a) == 2 and 1 <= a[0] <= a[1] <= 90
        if s["pii_free"] != (role is None):
            errs.append(f"{s['id']}: a scenario with PII needs a role, a PII-free one has none")
        elif role:
            who, others = role["persona"], role["others"]
            if who["gender"] not in ("male", "female", None) or not span(who["age"]) or len(others) > 2:
                errs.append(f"{s['id']}: bad persona role")
            if any(x.get("nationality") not in (None, "foreign", *FOREIGN) for x in [who] + others):
                errs.append(f"{s['id']}: unknown nationality in role")
            for o in others:
                if o["relation"] not in KIN + ("relative", "other") or o["gender"] not in ("male", "female", None) \
                        or not (o["age"] is None or span(o["age"])):
                    errs.append(f"{s['id']}: bad role for another person")
            if who["age"][1] < 15 and not any(o["relation"] == "parent" for o in others):
                errs.append(f"{s['id']}: a child persona needs a parent among the others")
        if s["pii_free"] != (not s["labels"]) or (s["pii_free"] and len(s["negatives"]) < 2):
            errs.append(f"{s['id']}: pii_free disagrees with labels, or too few look-alikes")
        if re.search(r"\d{6,}|@\w+\.", t):
            errs.append(f"{s['id']}: concrete value in text")
        c = s.get("collision")
        if c and (c["given"] not in col or not re.search(r"(?<!\w)" + re.escape(c["given"]) + r"(?!\w)", t)
                  or c["word"].lower() not in t.lower()):
            errs.append(f"{s['id']}: collision not usable")
    for d in doms:
        ss = [s for s in scs if s["domain"] == d]
        pii = collections.Counter(f for s in ss if not s["pii_free"] for f in s["fmts"])
        free = {f for s in ss if s["pii_free"] for f in s["fmts"]}
        if len(ss) < 40 or min(pii.get(f, 0) for f in fmts) < 4 or fmts - free:
            errs.append(f"domain {d}: {len(ss)} scenarios, weakest fmt {min(pii.get(f, 0) for f in fmts)}, PII-free fmts missing {sorted(fmts - free)}")
    return errs


# ---------------------------------------------------------------- axis sampler
ORG_SCEN_RE = re.compile(
    r"công ty|doanh nghiệp|hóa đơn|thuế|hợp đồng lao động|bảng lương|nhân sự|đối tác|nhà cung cấp|chi nhánh|đơn vị|mst", re.I
)
PERSONAL_ONLY_RE = re.compile(r"giấy khai sinh|ly hôn|kết hôn|thai sản|tiêm chủng|chứng sinh", re.I)


def collision_neg_kind(sc):
    """'place_name' for proper-noun place collisions (Hà Nội, Kiên Giang), 'name_as_word' for ordinary words."""
    col = sc.get("collision")
    if not col:
        return None
    return "place_name" if any(tok[0].isupper() and tok != "IV" for tok in col["word"].split()) else "name_as_word"


def compatible(c):
    """Pairwise constraints between axis values. Missing keys are not checked."""
    K, g = CFG["compat"], c.get
    fmt, reg, kw, cs = g("fmt"), g("register"), g("ctx_kw"), g("code_switch")
    if fmt and reg and reg not in K["fmt_register"][fmt]:
        return False
    if fmt and g("length") and g("length") not in K["fmt_length"][fmt]:
        return False
    if fmt and g("casing") == "upper" and fmt not in K["upper_fmts"]:
        return False
    if fmt and g("casing") == "lower" and fmt not in K["lower_fmts"]:
        return False
    if fmt and g("diacritics") == "telex_leftover" and fmt not in K["telex_fmts"]:
        return False
    if kw == "teencode" and ((fmt and fmt not in K["teencode_kw_fmts"]) or (reg and reg not in ("chat", "teencode_heavy"))):
        return False
    if reg == "teencode_heavy" and (kw in ("formal", "english") or cs == "english_carrier" or g("casing") == "upper"):
        return False
    if kw == "english" and cs == "none" and fmt and fmt not in K["structured_fmts"]:
        return False
    if cs == "english_carrier" and (kw in ("formal", "abbrev", "teencode") or g("diacritics") in ("mixed", "telex_leftover")):
        return False
    if g("density") == "dense" and g("length") == "short":
        return False
    if g("density") == "overlapping" and g("length") == "short" and fmt in TIGHT:
        return False
    if g("density") == "zero" and g("num_fmt") == "intl":
        return False
    if g("density") == "single" and g("num_fmt") == "mixed":
        return False
    return True


class Sampler:
    def __init__(self, rng, scenarios, split, total, seed_mode=False):
        self.rng, self.split, self.total, self.seed_mode = rng, split, total, seed_mode
        self.count = {a: collections.Counter() for a in AXES + ["address_era", "form", "label"]}
        self.sc_use, self.done, self.fmt_fallback = collections.Counter(), 0, 0
        hold = CFG["holdouts"]
        self.hold = {a: set(hold.get(a, [])) for a in ("fmt", "domain")}
        self.hold_form = set(hold.get("form", []))
        if split == "test_ood":
            self.scs = [s for s in scenarios if s["split"] == "test_ood" or s["domain"] in self.hold["domain"]]
        elif split is None:
            self.scs = scenarios
        else:
            self.scs = [s for s in scenarios if s["split"] == split and s["domain"] not in self.hold["domain"]]
        self.quota = CFG["label_quota_per_10k"]

    def _values(self, axis, ood_free):
        vals = list(CFG["marginals"][axis])
        if self.split not in (None, "test_ood") or (self.split is None and ood_free):
            vals = [v for v in vals if v not in self.hold.get(axis, ())]
        return vals

    def _pick(self, axis, allowed):
        """Steer toward the target marginal: weight each value by how far it is behind."""
        m = CFG["marginals"][axis]
        tot = sum(m[v] for v in m)
        w = [max(0.08 * m[v] / tot, m[v] / tot * (self.done + 1) - self.count[axis][v]) for v in allowed]
        return self.rng.choices(allowed, weights=w)[0]

    def need(self, label):
        """How far a label is behind its share of the quota, as a sampling weight."""
        w = max(0.05, self.quota[label] / 10000 * (self.done + 1) - self.count["label"][label])
        if self.seed_mode:  # in the seed plan every label has a floor, so a label under it pulls hard
            w = max(w, 0.5 * (CFG["seed_plan"]["min_label"] - self.count["label"][label]))
        return w

    def _scenario(self, card, want_collision, must_label=None):
        zero = card["density"] == "zero"
        pool = [s for s in self.scs if s["pii_free"] == zero and (not must_label or must_label in s["labels"])]
        if card.get("code_switch") == "english_carrier":
            # Ordinary-word Vietnamese collisions vanish when translated to English (e.g. "phấn hoa" -> "pollen")
            pool = [s for s in pool if collision_neg_kind(s) != "name_as_word"]
        tiers = [[s for s in pool if s["domain"] == card["domain"] and card["fmt"] in s["fmts"]],
                 [s for s in pool if card["fmt"] in s["fmts"] and s["domain"] not in self.hold["domain"] | {card["domain"]}
                  and not card.get("_fixed_domain")],
                 [s for s in pool if s["domain"] == card["domain"]]]
        for i, cand in enumerate(tiers):
            if card.get("num_fmt") == "mixed" and not zero:
                multi_num = [s for s in cand if sum(l in FORMATTABLE for l in s["labels"]) >= 2]
                if multi_num:
                    cand = multi_num
            if want_collision and any(s.get("collision") for s in cand):
                cand = [s for s in cand if s.get("collision")]
            if cand:
                self.fmt_fallback += i == 2
                low = min(self.sc_use[s["id"]] for s in cand)
                cand = [s for s in cand if self.sc_use[s["id"]] <= low + 1]
                w = [1.0 if zero else 0.2 + max(self.need(l) for l in s["labels"]) + sum(self.need(l) for l in s["labels"]) / len(s["labels"]) for s in cand]
                return self.rng.choices(cand, weights=w)[0]
        return None

    def card(self, fixed=None, ood_free=False):
        """One card, or None when the fixed values cannot be completed."""
        fixed, rng, c = dict(fixed or {}), self.rng, {}
        c["_fixed_domain"] = "domain" in fixed
        for axis in AXES:
            if axis in fixed:
                c[axis] = fixed[axis]
                continue
            allowed = [v for v in self._values(axis, ood_free) if compatible({**c, **fixed, axis: v})]
            if not allowed:
                return None
            c[axis] = self._pick(axis, allowed)
        if not compatible(c):
            return None
        sp = CFG["seed_plan"]
        must = fixed.get("_label")
        if must and c["density"] == "zero":
            return None
        sc = self._scenario(c, self.seed_mode and c["density"] != "zero" and rng.random() < sp["collision_share"] * 1.6, must)
        if sc is None:
            return None
        c["domain"] = sc["domain"]
        zero = c["density"] == "zero"
        labels = []
        if not zero:
            lo, hi = CFG["labels_by_density"][c["density"]]
            hi = min(hi, 2 if c["fmt"] in TIGHT else 3) if c["length"] == "short" and c["density"] != "single" else hi
            k = rng.randint(lo, hi)
            need = self.need
            if c["density"] == "single":
                head = sc["labels"][:3]
                labels = [must if must else rng.choices(head, weights=[need(l) for l in head])[0]]
            else:  # the first label is essential, the second nearly so, the rest go to whichever label is behind
                labels = sc["labels"][:1] + ([must] if must and must != sc["labels"][0] else [])
                rest = [l for l in sc["labels"][1:] + CFG["fmt_labels"].get(c["fmt"], []) if l not in labels]
                rest = list(dict.fromkeys(rest))  # the scenario's labels, then those the format itself carries
                while len(labels) < k and rest:
                    pick = rng.choices(rest, weights=[need(l) * (2.5 if l in sc["labels"][1:2] else 1) for l in rest])[0]
                    labels.append(pick)
                    rest.remove(pick)
        # constraints that depend on labels
        if sc.get("collision") and not zero and "PERSON" not in labels:
            if c["density"] != "single":
                labels = ["PERSON"] + labels
            elif not must:
                labels = ["PERSON"]
        if c["num_fmt"] == "intl" and "PHONE" not in labels:
            if "num_fmt" in fixed and not zero and ("PHONE" in sc["labels"] or c["density"] != "single"):
                labels = ["PHONE"] if c["density"] == "single" else labels + ["PHONE"]
            elif "num_fmt" in fixed and not zero:
                return None
            else:
                c["num_fmt"] = self._pick("num_fmt", [v for v in CFG["marginals"]["num_fmt"] if v != "intl" and (v != "mixed" or c["density"] != "single")])
        if c["casing"] == "upper" and not zero and "PERSON" not in labels:
            labels = ["PERSON"] + labels[: max(0, len(labels) - 1)] if c["density"] == "single" else ["PERSON"] + labels
        if c["num_fmt"] == "mixed" and not zero:
            have_fmt = [l for l in labels if l in FORMATTABLE]
            extra_fmt = [l for l in sc["labels"] if l in FORMATTABLE and l not in labels]
            while len(have_fmt) < 2 and extra_fmt and c["density"] != "single":
                pick = extra_fmt.pop(0)
                labels.append(pick)
                have_fmt.append(pick)
            if len(have_fmt) < 2:
                if "num_fmt" in fixed:
                    return None
                opts_nf = [v for v in CFG["marginals"]["num_fmt"] if v != "mixed" and (v != "intl" or "PHONE" in labels)]
                c["num_fmt"] = self._pick("num_fmt", opts_nf) if have_fmt else "plain"
        if c["num_fmt"] not in ("plain", "mixed") and not zero and not any(l in FORMATTABLE for l in labels):
            numeric = [l for l in sc["labels"] if l in FORMATTABLE]  # a number format needs a number to apply to
            if numeric and c["density"] != "single":
                labels.append(rng.choice(numeric))
            elif numeric and not must and c["casing"] != "upper" and not sc.get("collision"):
                labels = [rng.choice(numeric)]
            elif "num_fmt" in fixed:
                return None
            else:
                c["num_fmt"] = "plain"
        if c["density"] == "overlapping" and not zero:
            has_ov_pair = (sum(l in V.STRUCTURED for l in labels) >= 2
                           or ("PERSON" in labels and bool({"EMAIL", "USERNAME"} & set(labels))))
            if not has_ov_pair:
                cand_ov = [l for l in sc["labels"] + CFG["fmt_labels"].get(c["fmt"], [])
                           if l in V.STRUCTURED | {"EMAIL", "USERNAME"} and l not in labels]
                if cand_ov:
                    labels.append(cand_ov[0])
        forms = [] if zero else ["complete"]
        if not zero and c["density"] != "single":
            boost = sp["form_boost"] if self.seed_mode else 1.0
            numeric = [l for l in labels if l in NUMERIC]
            for f in FORMS_EXTRA:
                if f in self.hold_form and (self.split not in (None, "test_ood") or (self.split is None and ood_free)):
                    continue
                ok = bool(numeric) or (f in ("masked", "obfuscated") and ("PERSON" in labels or "EMAIL" in labels))
                if f == "split":
                    ok = bool(numeric) and c["fmt"] in CFG["compat"]["split_fmts"]
                want = fixed.get("_form") == f or rng.random() < CFG["form_extra"][f] / 100 * boost
                if ok and want and len(forms) < 3:
                    if f in ("masked", "obfuscated") and not numeric and "EMAIL" not in labels:
                        extra_id = [l for l in sc["labels"] + CFG["fmt_labels"].get(c["fmt"], [])
                                    if l in NUMERIC | {"EMAIL"} and l not in labels]
                        if extra_id:
                            labels.append(extra_id[0])
                            if extra_id[0] in NUMERIC:
                                numeric.append(extra_id[0])
                    forms.append(f)
            if fixed.get("_form") and fixed["_form"] not in forms:
                return None
        era = "na"
        if "ADDRESS" in labels:
            era = fixed.get("address_era") or self._pick("address_era", list(CFG["marginals"]["address_era"]))
        elif fixed.get("address_era", "na") != "na":
            return None
        if zero:
            negs = list(sc["negatives"])
        else:
            k_neg = min(len(sc["negatives"]), 1 if c["length"] == "short" else 2)
            col_kind = collision_neg_kind(sc)
            if col_kind and col_kind in sc["negatives"]:
                rest_negs = [x for x in sc["negatives"] if x != col_kind]
                negs = [col_kind] + rng.sample(rest_negs, min(len(rest_negs), max(0, k_neg - 1)))
            else:
                negs = rng.sample(sc["negatives"], k_neg)
        c.pop("_fixed_domain")
        c.update(address_era=era, form_targets=forms, labels_required=labels, negatives_required=negs, scenario=sc["text"])
        undisc_cfg = CFG.get("undisclosed_example", {})
        if c["density"] != "single" and c["fmt"] in undisc_cfg and isinstance(undisc_cfg[c["fmt"]], (int, float)):
            if rng.random() < undisc_cfg[c["fmt"]]:
                c["disclosed_example"] = True
        return c, sc

    def commit(self, c, sc):
        self.done += 1
        self.sc_use[sc["id"]] += 1
        for a in AXES:
            self.count[a][c[a]] += 1
        self.count["address_era"][c["address_era"]] += 1
        for f in c["form_targets"]:
            self.count["form"][f] += 1
        for l in c["labels_required"]:
            self.count["label"][l] += 1


def pair_counts(cards):
    pc = collections.Counter()
    for c in cards:
        for a, b in itertools.combinations(AXES, 2):
            pc[(a, c[a], b, c[b])] += 1
    return pc


_FEASIBLE = {}


def feasible_pairs(values):
    """Value pairs that at least one complete, compatible card can contain."""
    key = json.dumps(values, sort_keys=True)
    if key not in _FEASIBLE:
        hub = ["fmt", "register", "ctx_kw", "code_switch", "casing", "diacritics", "density", "length", "num_fmt"]
        seen = set()
        for combo in itertools.product(*(values[a] for a in hub)):
            c = dict(zip(hub, combo))
            if compatible(c):
                seen.update((a, c[a], b, c[b]) for a, b in itertools.combinations(AXES, 2) if a in c and b in c)
        out = []
        for a, b in itertools.combinations(AXES, 2):
            for va in values[a]:
                for vb in values[b]:
                    if "domain" in (a, b) or (a, va, b, vb) in seen:
                        out.append((a, va, b, vb))
        _FEASIBLE[key] = out
    return _FEASIBLE[key]


def sample_cards(n, split, rng, scenarios, prefix, seed_mode=False, min_pair=None):
    """Sample n cards. Most come from the steered marginals. In seed mode the floors (forms, labels, axis
    values) are then met by upgrading compatible cards first and adding targeted cards second; whatever
    budget is left goes to value pairs that have not appeared yet."""
    S = Sampler(rng, scenarios, split, n, seed_mode)
    out, notes = [], []
    ood = split == "test_ood"
    sp = CFG["seed_plan"]
    hold_items = [("fmt", v) for v in CFG["holdouts"]["fmt"]] + [("domain", v) for v in CFG["holdouts"]["domain"]] + \
                 [("_form", v) for v in CFG["holdouts"]["form"]]
    cap = {"medium": 5, "overlapping": 6, "dense": 9}

    def add(fixed=None, ood_free=False):
        for _ in range(40):
            got = S.card(fixed, ood_free)
            if got:
                S.commit(*got)
                out.append(got)
                return True
        return False

    def plain():
        if ood:
            a, v = hold_items[len(out) % len(hold_items)]
            return add({a: v, **({"density": rng.choice(["medium", "dense", "overlapping"])} if a == "_form" else {})})
        if seed_mode:  # a share of seed cards may use held-out values; those go to the seed-test pool
            return add() if rng.random() < sp["seed_test_share"] * 0.6 else add(ood_free=True)
        return add()

    while len(out) < int(n * (0.64 if seed_mode else 0.95)):
        plain()

    if seed_mode:
        some = ["medium", "medium", "dense", "overlapping"]
        for f in FORMS_EXTRA:  # forms: upgrade cards that can carry the form, then add
            cands = [c for c, _ in out if f not in c["form_targets"] and 0 < len(c["form_targets"]) < 3 and c["density"] in cap
                     and (any(l in NUMERIC for l in c["labels_required"]) or (f in ("masked", "obfuscated") and {"PERSON", "EMAIL"} & set(c["labels_required"])))
                     and (f != "split" or (c["fmt"] in CFG["compat"]["split_fmts"] and any(l in NUMERIC for l in c["labels_required"])))]
            rng.shuffle(cands)
            while S.count["form"][f] < sp["min_form"] and cands:
                cands.pop()["form_targets"].append(f)
                S.count["form"][f] += 1
            while S.count["form"][f] < sp["min_form"] and len(out) < n:
                fx = {"_form": f, "density": rng.choice(some), **({"fmt": rng.choice(CFG["compat"]["split_fmts"])} if f == "split" else {})}
                if not add(fx):
                    notes.append(f"form floor not reached: {f}")
                    break
        for label in sorted(sorted(V.LABELS), key=lambda l: S.count["label"][l]):  # labels: same two steps
            cands = [(c, sc) for c, sc in out if (label in sc["labels"] or label in CFG["fmt_labels"].get(c["fmt"], []))
                     and label not in c["labels_required"]
                     and c["density"] in cap and len(c["labels_required"]) < cap[c["density"]]
                     and not (c["length"] == "short" and c["fmt"] in TIGHT)]
            rng.shuffle(cands)
            while S.count["label"][label] < sp["min_label"] and cands:
                c, sc = cands.pop()
                c["labels_required"].append(label)
                S.count["label"][label] += 1
                if label == "ADDRESS" and c["address_era"] == "na":
                    c["address_era"] = S._pick("address_era", list(CFG["marginals"]["address_era"]))
                    S.count["address_era"][c["address_era"]] += 1
            while S.count["label"][label] < sp["min_label"] and len(out) < n:
                if not add({"_label": label, "density": rng.choice(["single"] + some)}):
                    notes.append(f"label floor not reached: {label}")
                    break
        for a in AXES:
            for v in CFG["marginals"][a]:
                while S.count[a][v] < sp["min_axis_value"] and len(out) < n:
                    if not add({a: v}):
                        break
        short = [l for l in sorted(V.LABELS) if S.count["label"][l] < sp["min_label"]]
        if short:
            notes.append("card budget ran out before these labels reached the floor: " + ", ".join(short))
        for f in CFG["marginals"]["fmt"]:  # every format needs at least one PII-free card
            if not any(c["fmt"] == f and c["density"] == "zero" for c, _ in out) and len(out) < n:
                add({"fmt": f, "density": "zero"})

    values = {a: [v for v in CFG["marginals"][a] if seed_mode or ood or v not in CFG["holdouts"].get(a, [])] for a in AXES}
    min_pair = min_pair if min_pair is not None else CFG["pairwise_min"]["seed" if seed_mode else "bulk"]
    min_pair = min(min_pair, max(1, n // 400))
    if not ood:
        pc = pair_counts([c for c, _ in out])
        for a, va, b, vb in sorted((q for q in feasible_pairs(values) if pc[q] < min_pair), key=lambda q: pc[q]):
            if len(out) >= n:
                break
            if pair_counts([out[-1][0]])[(a, va, b, vb)] or pc[(a, va, b, vb)] >= min_pair:
                continue
            if add({a: va, b: vb}):
                pc.update(pair_counts([out[-1][0]]))
            else:
                notes.append(f"pair not reachable: {a}={va} with {b}={vb}")
    while len(out) < n:
        if not plain():
            break
    return [({"axis_card_id": f"{prefix}-{i:06d}", **c}, sc) for i, (c, sc) in enumerate(out, 1)], S, notes


def uses_holdout(c):
    h = CFG["holdouts"]
    return c["fmt"] in h["fmt"] or c["domain"] in h["domain"] or any(f in h["form"] for f in c["form_targets"])


# ---------------------------------------------------------------- personas for cards, value packs, messages
class PersonaPicker:
    def __init__(self, bank, rng):
        self.rng, self.use = rng, collections.Counter()
        self.by_split = collections.defaultdict(list)
        self.by_id = {p["persona_id"]: p for p in bank}
        for p in bank:
            self.by_split[p["split"]].append(p)

    def kin(self, p, o):
        """The persona's relatives in the bank who can be the person `o` of a scenario's role."""
        rels = BANK_REL.get(o["relation"], (o["relation"],))
        out = [self.by_id[r["persona_id"]] for r in p["relations"] if r["relation"] in rels]
        return [q for q in out if (not o.get("gender") or q["gender"] == o["gender"])
                and (not o.get("age") or o["age"][0] <= AGE(q) <= o["age"][1])]

    def owns(self, p, labels):
        """True if every identifier is the persona's own or, for a minor, a parent's."""
        parents = [self.by_id[r["persona_id"]] for r in p["relations"] if r["relation"] == "parent"] if AGE(p) < 18 else []
        return all(l in p["values"] or any(l in q["values"] for q in parents) for l in labels)

    def pick(self, card, sc, split):
        nat = ((sc.get("role") or {}).get("persona") or {}).get("nationality")
        home = [p for p in self.by_split[split] if p["nationality"] == VIET]
        pool = home
        if nat:  # a scenario about a foreigner: that nationality if the split has one, else any foreigner
            away = [p for p in self.by_split[split] if p["nationality"] != VIET]
            pool = [p for p in away if p["nationality"] == nat] or away or home
        col = sc.get("collision")
        if col:  # the collision name outranks everything else
            pool = [p for p in pool if p["name"].split()[-1] == col["given"]] or pool
        age, gender, kind = role_hint(sc, card)  # then gender, then age, then the family the scene needs
        if gender:
            pool = [p for p in pool if p["gender"] == gender] or pool
        aged = [p for p in pool if age[0] <= AGE(p) <= age[1]]
        if not aged:  # nobody fits: the nearest in age, and never a minor in an adult's place
            near = [p for p in pool if (AGE(p) >= 18) == (age[0] >= 18)] or pool
            gap = lambda p: max(age[0] - AGE(p), AGE(p) - age[1])
            aged = [p for p in near if gap(p) == min(gap(q) for q in near)]
        pool = [p for p in aged if kind and p["employer_kind"] == kind] or aged
        fam = [o for o in (sc.get("role") or {}).get("others", []) if o["relation"] in KIN and not o.get("nationality")]
        if fam:
            pool = [p for p in pool if all(self.kin(p, o) for o in fam)] or [p for p in pool if any(self.kin(p, o) for o in fam)] or pool
        if not col:
            kinds = CFG["domain_occupation_kinds"].get(card["domain"])
            pref = [p for p in pool if p["employer_kind"] in kinds] if kinds else []
            if pref and self.rng.random() < 0.6:
                pool = pref
        if {"ORGANIZATION", "JOB_TITLE"} & set(card["labels_required"]):
            pool = [p for p in pool if p["employer"]] or pool
        # every identifier the card requires must exist: the persona's own or, for a minor, a parent's
        need = [l for l in card["labels_required"] if l in PERSON_KEYS]
        pool = [p for p in pool if self.owns(p, need)] or [p for p in home if self.owns(p, need) and AGE(p) >= 18]
        low = min(self.use[p["persona_id"]] for p in pool)
        p = self.rng.choice([p for p in pool if self.use[p["persona_id"]] == low])
        self.use[p["persona_id"]] += 1
        return p

    def others(self, card, sc, p, split):
        """Further people for the scene, as (relation, persona, is_relative). Family roles are filled from
        the persona's household where it has such a relative, otherwise by a stranger of fitting age and
        gender. A minor always brings a parent. Row formats get extra unrelated people."""
        rng, age, labels = self.rng, AGE(p), card["labels_required"]
        lacks = [l for l in labels if l in PERSON_KEYS and l not in p["values"]]
        if card["density"] == "single" and not (age < 18 and (age < 15 or lacks)):
            return []  # density=single forbids extra people unless a minor needs a parent's identifier
        given = p["name"].split()[-1]  # strangers with the persona's given name would only confuse
        everyone = [q for q in self.by_split[split] if q["persona_id"] != p["persona_id"] and q["name"].split()[-1] != given]
        pool = [q for q in everyone if q["nationality"] == VIET]
        away = [q for q in everyone if q["nationality"] != VIET]
        roles = [] if card["density"] == "single" else [dict(o) for o in (sc.get("role") or {}).get("others", [])]
        if age < 18 and (age < 15 or lacks) and not any(o["relation"] == "parent" for o in roles):
            roles.insert(0, {"relation": "parent", "gender": None, "age": None})
        out, taken = [], {p["persona_id"]}
        for o in roles[:3]:
            rel = o["relation"]
            kin = [q for q in self.kin(p, o) if q["persona_id"] not in taken] if rel in KIN + ("relative",) and not o.get("nationality") else []
            if lacks and rel == "parent":
                kin = [q for q in kin if all(l in q["values"] for l in lacks)] or kin
            if kin:
                q, linked = rng.choice(kin), True
                rel = next(r["relation"] for r in p["relations"] if r["persona_id"] == q["persona_id"])  # the exact tie
            else:  # nobody in the household fits: a stranger of the right gender and age
                want = o.get("gender") or ({"male": "female", "female": "male"}[p["gender"]] if rel == "spouse" else
                                           p["gender"] if rel == "partner" else None)
                lo, hi = o.get("age") or (1, 90)
                lo, hi = {"spouse": (max(lo, age - 8, 18), min(hi, age + 8)), "partner": (max(lo, age - 8, 18), min(hi, age + 8)),
                          "child": (lo, min(hi, age - 18)),
                          "parent": (max(lo, age + 18), hi)}.get(rel, (max(lo, 18) if not o.get("age") else lo, hi))
                src = ([q for q in away if q["nationality"] == o["nationality"]] or away) if o.get("nationality") else pool
                fit = [q for q in src if q["persona_id"] not in taken and (not want or q["gender"] == want) and lo <= AGE(q) <= hi]
                if rel in ("child", "parent", "relative", "sibling"):  # a father and his child share the family name, kin often do
                    same = [q for q in fit if surname_of(q["name"]) == surname_of(p["name"])]
                    if rel in ("relative", "sibling") or (rel == "child" and p["gender"] == "male") or (rel == "parent" and want == "male"):
                        fit = same or fit
                if not fit:
                    continue
                q, linked = rng.choice(fit), False
            out.append((rel, q, linked))
            taken.add(q["persona_id"])
        rows = ROW_FMTS.get(card["fmt"], 0) if card["density"] in ("medium", "dense", "overlapping") else 0
        adults = [q for q in pool if AGE(q) >= 18]
        if age < 18:  # a pupil's table holds other pupils
            adults = [q for q in pool if abs(AGE(q) - age) <= 2] or adults
        elif age < 25:  # and a student's table other young people
            adults = [q for q in adults if AGE(q) <= age + 5] or adults
        while sum(1 for o in out if not o[2]) < rows and len(adults) > len(taken):
            q = rng.choice(adults)
            if q["persona_id"] not in taken:
                out.append(("other", q, False))
                taken.add(q["persona_id"])
        return out


def build_pack(card, p, rng, pack_id, others=(), who=None):
    """The values a generator may use for this card. Canonical forms; the model chooses how to write them."""
    v, labels, pack, notes = p["values"], card["labels_required"], {"value_pack_id": pack_id}, []
    if who:
        notes.append(f"The persona's part in this scene: {who}.")
    for label in labels:
        if label in v:
            pack[label] = v[label]
        elif label == "ADDRESS":
            era = card["address_era"]
            pack[label] = {"pre_2025": p["addr_pre"], "post_2025": p["addr_post"]} if era == "both" else \
                p["addr_pre"] if era == "pre_2025" else p["addr_post"]
        elif label == "OTHER_ID":
            text, opts = card["scenario"].lower(), OTHER_ID[card["domain"]]
            named = [o for o in opts if o[0] in text or o[0].split(" ", 1)[1] in text]  # the kind the scenario speaks of
            named = named or [o for dom in sorted(OTHER_ID) for o in OTHER_ID[dom] if o[0] in text]  # or another domain's
            kind, make = rng.choice(named or opts)
            pack[label] = {"kind": kind, "value": clean(lambda: make(rng))}
        elif label == "ORGANIZATION":
            pack[label] = p["employer"] or "(không có nơi làm việc; có thể dùng trường hoặc đơn vị của người thân)"
        elif label == "JOB_TITLE":
            pack[label] = p["occupation"] or "(chưa đi học; có thể dùng nghề của người thân)"
        elif label == "AGE":
            pack[label] = str(YEAR - p["birth_year"])
        elif label == "GENDER":
            pack[label] = "Nam" if p["gender"] == "male" else "Nữ"
        elif label == "NATIONALITY":  # a Việt kiều holds another country's passport
            abroad = re.search(r"việt kiều|định cư (ở )?nước ngoài", card["scenario"].lower())
            pack[label] = rng.choice(["Hoa Kỳ", "Úc", "Canada", "Pháp", "Đức"]) if abroad and p["nationality"] == VIET else p["nationality"]
        elif label == "MARITAL_STATUS":
            pack[label] = p["marital_status"]
        elif label == "ETHNICITY":
            pack[label] = p["ethnicity"] or "(không áp dụng với người nước ngoài)"
        elif label == "RELIGION":
            pack[label] = p["religion"] if p["religion"] != "Không" and rng.random() < 0.9 else \
                rng.choice([r[0] for r in NAMES["religion"] if r[0] != "Không"])
    def card_of(q):  # a scenario about a credit card gets an international number; otherwise a fixed share does
        credit = re.search(r"tín dụng|visa|mastercard|jcb|credit|thẻ quốc tế", card["scenario"].lower())
        intl = "CARD_NUMBER_INTL" in q["values"] and (credit or random.Random(f"{pack_id}-{q['persona_id']}").random() < CFG["intl_card_share"])
        return (q["values"]["CARD_NUMBER_INTL"], q["intl_card"]) if intl else (q["values"]["CARD_NUMBER"], None)

    if "CARD_NUMBER" in pack:
        pack["CARD_NUMBER"], scheme = card_of(p)
        if scheme:
            notes.append(f"CARD_NUMBER is an international {scheme.capitalize() if scheme != 'jcb' else 'JCB'} card.")
    for label, table in SOFT.items():
        hit = [val for pattern, val in table if re.search(pattern, card["scenario"].lower())]
        if label in pack and hit:
            pack[label] = hit[0]
    if YEAR - p["birth_year"] < 18 and "MARITAL_STATUS" in pack:
        pack["MARITAL_STATUS"] = "Độc thân"
    if "EMAIL" in pack and "WORK_EMAIL" in v and card["domain"] in ("hr", "legal", "general_llm") and rng.random() < 0.5:
        pack["EMAIL"] = v["WORK_EMAIL"]
    if card["density"] == "overlapping":
        if {"BANK_ACCOUNT", "PHONE"} <= set(pack) and rng.random() < 0.6:
            pack["BANK_ACCOUNT"] = "0" + pack["PHONE"][3:]
            notes.append("BANK_ACCOUNT is the person's phone number used as the account number: tag it BANK_ACCOUNT+PHONE where it is introduced as an account.")
        elif {"NATIONAL_ID", "TAX_CODE"} <= set(labels) and "NATIONAL_ID" in pack and rng.random() < 0.6:
            pack["TAX_CODE"] = pack["NATIONAL_ID"]
            notes.append("The personal tax code is the citizen ID number: tag it NATIONAL_ID+TAX_CODE.")
    free = [l for l in labels if l in FREE_TEXT]
    if free:
        notes.append("Write these yourself, fitting the scenario: " + ", ".join(free) + ".")
    ob = CFG["org_block"]
    sc_text = card["scenario"]
    org_match = bool(ORG_SCEN_RE.search(sc_text))
    personal_only = bool(PERSONAL_ONLY_RE.search(sc_text)) and "ORGANIZATION" not in labels and not org_match
    if p["org"] and (
        (card["domain"] in ob["domains"] and card["fmt"] in ob["fmts"] and not personal_only)
        or (org_match and card["fmt"] in (*ob["fmts"], "support_ticket", "json", "code"))
    ):
        era = "addr_pre" if card["address_era"] == "pre_2025" else "addr_post"
        pack["ORG"] = {"name": p["org"]["name"], "TAX_CODE": p["org"]["TAX_CODE"], "PHONE": p["org"]["PHONE"], "ADDRESS": p["org"][era]}
        notes.append("ORG holds the employer's own identifiers. Use them only if the text needs them, tagged with owner org.")
    la = lookalike_pack(card, rng)
    if la:
        pack["LOOKALIKES"] = la
    if card.get("disclosed_example"):
        notes.append("Include 1-2 format-example or sample-data PII-shaped values (such as a documentation example or mock fixture entry) "
                     "tagged disclosed: false. Keep all real pack values tagged disclosed: true.")
    if card["length"] == "short" and card["fmt"] in ("chat_turn", "sms_zalo") and card["density"] in ("single", "medium"):
        if rng.random() < CFG.get("ultra_short_share", 0):
            notes.append("Keep this message very brief (10-25 words), like a real quick chat or SMS.")
    if others:
        era = "addr_pre" if card["address_era"] == "pre_2025" else "addr_post"
        block = []
        for relation, q, linked in others:
            o = {"relation": relation, "name": q["name"], "gender": q["gender"], "DATE_OF_BIRTH": q["values"]["DATE_OF_BIRTH"]}
            if q["nationality"] != VIET:
                o["nationality"] = q["nationality"]
            o.update({l: q["values"][l] for l in labels if l in PERSON_KEYS and l in q["values"]})
            if "CARD_NUMBER" in o:
                o["CARD_NUMBER"], scheme = card_of(q)
                if scheme:
                    o["card"] = scheme
            if {"BANK_ACCOUNT", "CARD_NUMBER"} & set(o):
                o["bank"] = q["bank"]
            if relation == "parent" and AGE(p) < 15 and "PHONE" in q["values"]:
                o["PHONE"] = q["values"]["PHONE"]  # whoever acts for a child leaves a contact number
            # relatives at the same address need no second copy; a stand-in spouse or child lives with the persona
            if "ADDRESS" in labels and q[era] != p[era] and (linked or relation not in ("spouse", "child")):
                o["ADDRESS"] = q[era]
            block.append(o)
        pack["OTHER_PEOPLE"] = block
        notes.append("OTHER_PEOPLE are further people for the scene. `relation` is what each one is to the persona; a spouse, "
                     "partner, child, parent, sibling, grandparent or grandchild is exactly that. Anyone marked other can be any remaining party or a table row. "
                     "Use them when the text needs someone besides the persona, instead of inventing identifiers.")
        lacks = [l for l in labels if l in PERSON_KEYS and l not in pack]
        if AGE(p) < 18 and lacks:
            notes.append(f"The persona is {AGE(p)} years old and has no {', '.join(lacks)} of their own: use the parent's.")
        elif AGE(p) < 15:
            notes.append(f"The persona is {AGE(p)} years old. The parent writes or is the contact; the parent's phone is there if the text needs one.")
    if notes:
        pack["notes"] = notes
    return pack


def lookalike_pack(card, rng):
    d = dt.date(YEAR, rng.randint(1, 12), rng.randint(1, 28))
    make = {"hotline": lambda: rng.choice(["1800", "1900"]) + clean(lambda: rdigits(rng, rng.choice([4, 6]))),
            "amount": lambda: rng.choice([f"{rng.randint(15, 990)}.000đ", f"{rng.randint(1, 48)}.{rng.randint(1, 9)}00.000 VND", f"{rng.randint(20, 900)}k"]),
            "ref_id": lambda: rng.choice(["HD", "DH", "TK", "GD", "YC"]) + str(YEAR) + clean(lambda: rdigits(rng, 6)),
            "non_dob_date": lambda: d.strftime("%d/%m/%Y"),
            "product_code": lambda: rng.choice(["ST", "MX", "SP", "GOI", "KM"]) + clean(lambda: rdigits(rng, 3)) + rng.choice(["", "K", "N", "-A"]),
            "otp": lambda: clean(lambda: rdigits(rng, 6))}
    return {k: make[k]() for k in card["negatives_required"] if k in make}


def spare_values(rng, n=2):
    return (f"Spare values, for other people or companies in a record (do not invent these kinds): "
            f"TAX_CODE, personal: {', '.join(V.gen_tax_code(rng) for _ in range(n))}. "
            f"TAX_CODE, company: {', '.join(V.gen_tax_code(rng, company=True) for _ in range(n))}. "
            f"CARD_NUMBER: {V.gen_card_number(rng)} (domestic), {V.gen_card_number(rng, scheme='visa')} (Visa).")


def item_text(card, persona, pack):
    j = lambda o: json.dumps(o, ensure_ascii=False, indent=1)
    head = f"### Item {card['axis_card_id']}\nCard:\n{j(card)}\n"
    if persona is None:
        return head + f"PII-free item. Persona: none (persona_id null).\nLook-alike pack: {json.dumps(pack, ensure_ascii=False)}\n"
    return head + f"Persona (use it exactly):\n{json.dumps(public_persona(persona, card), ensure_ascii=False)}\nValue pack:\n{j(pack)}\n"


def make_batches(rows, rng, *, capacity=None):
    """Group rows (dicts with card) into requests by length weight. A scenario appears once per request:
    a second card on the same scenario waits for the next one."""
    cap = CFG["batching"]["capacity"] if capacity is None else capacity
    w = CFG["batching"]["weight"]
    batches, queue = [], list(rows)
    while queue:
        cur, load_, seen, rest = [], 0, set(), []
        for r in queue:
            cost, sid = w[r["card"]["length"]], r["card"]["scenario"]
            if (cur and load_ + cost > cap) or sid in seen:
                rest.append(r)
                continue
            cur.append(r)
            load_ += cost
            seen.add(sid)
        batches.append(cur)
        queue = rest
    return batches


def assemble(cards, bank, rng, pool_of=None):
    """Attach a persona and a pack to every card. Returns rows: card, scenario, persona, pack, pool."""
    picker, rows = PersonaPicker(bank, rng), []
    for c, sc in cards:
        pool = pool_of(c) if pool_of else None
        split = {"exemplar": "train", "seed_test": "test", "seed_test_ood": "test_ood"}.get(pool, pool)
        if c["density"] == "zero":
            lp = lookalike_pack(c, rng)
            if c.get("disclosed_example"):
                lp["notes"] = ["Include 1-2 format-example or sample-data PII-shaped values tagged disclosed: false (no disclosed PII)."]
            elif c["length"] == "short" and c["fmt"] in ("chat_turn", "sms_zalo") and rng.random() < CFG.get("ultra_short_share", 0):
                lp["notes"] = ["Keep this message very brief (10-25 words), like a real quick chat or SMS."]
            rows.append({"card": c, "scenario": sc, "persona": None, "pack": lp, "pool": pool})
            continue
        p = picker.pick(c, sc, split)
        others = picker.others(c, sc, p, split)
        (lo, hi), gender, _ = role_hint(sc, c)
        role = (sc.get("role") or {}).get("persona") or {}
        fits = lo <= AGE(p) <= hi and gender in (None, p["gender"]) and (not role.get("nationality") or p["nationality"] != VIET)
        rows.append({"card": c, "scenario": sc, "persona": p, "pool": pool, "others": others,
                     "pack": build_pack(c, p, rng, "vp-" + c["axis_card_id"].split("-", 1)[1], others, role.get("who") if fits else None)})
    return rows


def coverage_report(rows, S, notes, title):
    cards = [r["card"] for r in rows]
    n = len(cards)
    out = [f"# {title}", "", f"{n} cards. Scenarios used: {len(S.sc_use)}. Format fallbacks (scenario did not list the card's fmt): {S.fmt_fallback}.", ""]
    out += ["## Axis values (count, share, target share)", ""]
    for a in AXES + ["address_era"]:
        m = CFG["marginals"][a]
        tot = sum(m.values())
        denom = n if a != "address_era" else max(1, sum(S.count[a][v] for v in m))
        out.append(f"- **{a}**: " + ", ".join(f"{v} {S.count[a][v]} ({100 * S.count[a][v] / denom:.0f}%, target {100 * m[v] / tot:.0f}%)" for v in m))
    out += ["", "## Forms", "", "- " + ", ".join(f"{f} {S.count['form'][f]}" for f in ["complete"] + FORMS_EXTRA)]
    out += ["", "## Labels required", "",
            "Cards requiring each label, and that label's share of all required labels against its share of the span quota. "
            "The quota in sampling.json counts spans in finished records, where a value is often mentioned more than once, "
            "so it is audited on records. Here it only steers the mix; LOW marks a label at under 60% of its quota share.", ""]
    total_l, total_q = max(1, sum(S.count["label"].values())), sum(CFG["label_quota_per_10k"].values())
    for l, q in sorted(CFG["label_quota_per_10k"].items(), key=lambda x: -x[1]):
        k = S.count["label"][l]
        share, want = 100 * k / total_l, 100 * q / total_q
        out.append(f"- {l}: {k} cards ({share:.1f}% of required labels, quota share {want:.1f}%){' LOW' if share < 0.6 * want else ''}")
    pc = pair_counts(cards)
    hold_free = all(not uses_holdout(c) for c in cards)
    values = {a: [v for v in CFG["marginals"][a] if not hold_free or v not in CFG["holdouts"].get(a, [])] for a in AXES}
    fp = feasible_pairs(values)
    missing = [p for p in fp if pc[p] == 0]
    out += ["", "## Pairwise coverage", "", f"{len(fp) - len(missing)} of {len(fp)} compatible value pairs appear at least once; "
            f"the least covered pair appears {min(pc[p] for p in fp)} times."]
    out += [f"- missing: {a}={va} with {b}={vb}" for a, va, b, vb in missing[:30]]
    col = sum(1 for r in rows if r["scenario"].get("collision"))
    out += ["", "## Other", "", f"- Cards with a planted name collision: {col}", f"- PII-free cards: {S.count['density']['zero']}",
            f"- Distinct personas: {len({r['persona']['persona_id'] for r in rows if r['persona']})}"]
    with_p = [r for r in rows if r["persona"]]
    age, fam = collections.Counter(), collections.Counter()
    for r in with_p:
        lo, hi = role_hint(r["scenario"], r["card"])[0]
        age["under 15" if AGE(r["persona"]) < 15 else "15 to 17" if AGE(r["persona"]) < 18 else "adult"] += 1
        age["off"] += not lo <= AGE(r["persona"]) <= hi
        for rel, _, linked in r.get("others", []):
            fam["family"] += linked or rel in KIN
            fam["linked"] += linked
    out += [f"- Persona age: under 15 on {age['under 15']} cards, 15 to 17 on {age['15 to 17']}, adult on {age['adult']}",
            f"- Persona outside the age range its scenario asks for: {age['off']} cards",
            f"- Cards with further people in the pack: {sum(1 for r in with_p if r.get('others'))}",
            f"- Family roles (spouse, partner, child, parent, sibling) filled by a relative from the persona's household: {fam['linked']} of {fam['family']}"]
    if notes:
        out += ["", "## Notes", ""] + [f"- {x}" for x in sorted(set(notes))[:40]]
    return "\n".join(out) + "\n"


def write_plan(rows, outdir, S, notes, title):
    outdir.mkdir(parents=True, exist_ok=True)
    dump = lambda name, obj: (outdir / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    dump("cards.json", [r["card"] for r in rows])
    dump("packs.json", {r["card"]["axis_card_id"]: r["pack"] for r in rows})
    seen = {}
    for r in rows:
        if r["persona"]:
            seen[r["persona"]["persona_id"]] = {k: v for k, v in r["persona"].items() if k not in ("values", "org", "split")}
    dump("personas.json", list(seen.values()))
    dump("assignments.json", [{"axis_card_id": r["card"]["axis_card_id"], "scenario_id": r["scenario"]["id"],
                               "persona_id": r["persona"]["persona_id"] if r["persona"] else None,
                               "pool": r["pool"], "model": r.get("model"), "batch": r.get("batch")} for r in rows])
    (outdir / "coverage_report.md").write_text(coverage_report(rows, S, notes, title), encoding="utf-8")


# ---------------------------------------------------------------- commands
def read_bank():
    path = A / "personas.jsonl"
    if not path.exists():
        sys.exit("assets/personas.jsonl is missing; run: assets.py personas")
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def cmd_personas(n=2000, seed=1):
    bank = build_bank(int(n), int(seed))
    errs = [e for p in bank for e in check_persona(p)] + check_households(bank)
    if errs:
        sys.exit("invalid personas:\n" + "\n".join(errs[:20]))
    (A / "personas.jsonl").write_text("".join(json.dumps(p, ensure_ascii=False) + "\n" for p in bank), encoding="utf-8")
    names = [p["name"] for p in bank]
    ages = collections.Counter("under 15" if AGE(p) < 15 else "15 to 17" if AGE(p) < 18 else "adult" for p in bank)
    rels = collections.Counter(r["relation"] for p in bank for r in p["relations"])
    print(f"wrote {len(bank)} personas in {len({p['household'] for p in bank})} households; unique full names "
          f"{len(set(names)) / len(names):.2f}; splits {dict(collections.Counter(p['split'] for p in bank))}; "
          f"ages {dict(ages)}; relation links {dict(rels)}")


def cmd_seed_plan(seed=7):
    rng, sp = random.Random(int(seed)), CFG["seed_plan"]
    cards, S, notes = sample_cards(sp["n"], None, rng, load_scenarios(), "ac-seed", seed_mode=True)
    pool_of = lambda c: "seed_test_ood" if uses_holdout(c) else None
    # cards free of held-out values: a fixed share goes to the seed-test pool, the rest become exemplars
    free = [c for c, _ in cards if not uses_holdout(c)]
    test_ids = {c["axis_card_id"] for c in rng.sample(free, max(sp["seed_test_min"], int(sp["n"] * sp["seed_test_share"]) - (len(cards) - len(free))))}
    pool = lambda c: pool_of(c) or ("seed_test" if c["axis_card_id"] in test_ids else "exemplar")
    rows = assemble(cards, read_bank(), rng, pool)
    out = ROOT / "seed"
    (out / "batches").mkdir(parents=True, exist_ok=True)
    for old in (out / "batches").glob("*.txt"):
        old.unlink()
    for model, parity in (("fable", 0), ("gemini", 1)):
        mine = [r for i, r in enumerate(rows, 1) if i % 2 == parity]
        for b, batch in enumerate(make_batches(sorted(mine, key=lambda r: CFG["batching"]["weight"][r["card"]["length"]]), rng), 1):
            name = f"{model}_{b:03d}"
            text = "Write one record per item below, in order.\n\n" + spare_values(rng) + "\n\n" + \
                   "\n".join(item_text(r["card"], r["persona"], r["pack"]) for r in batch)
            (out / "batches" / f"{name}.txt").write_text(text, encoding="utf-8")
            for r in batch:
                r["model"], r["batch"] = model, name
    write_plan(rows, out, S, notes, "Seed plan coverage")
    print(f"wrote {len(rows)} cards and {len(list((out / 'batches').glob('*.txt')))} batch messages to {out}")
    return rows, S


def cmd_sample(n, split, out, seed=1, stage="bulk"):
    rng = random.Random(f"{seed}-{split}")
    cards, S, notes = sample_cards(int(n), split, rng, load_scenarios(), f"ac-{stage}-{split.replace('_', '')}")
    rows = assemble(cards, read_bank(), rng, lambda c: split)
    write_plan(rows, Path(out), S, notes, f"Card sample: {n} cards for split {split}")
    print(f"wrote {len(rows)} cards to {out}")


def cmd_batches(folder, exemplars=None, per_request=3):
    folder = Path(folder)
    rng = random.Random(folder.name)
    rd = lambda name: json.loads((folder / name).read_text(encoding="utf-8"))
    cards, packs = rd("cards.json"), rd("packs.json")
    bank = {p["persona_id"]: p for p in read_bank()}
    who = {a["axis_card_id"]: a["persona_id"] for a in rd("assignments.json")}
    pool = json.loads(Path(exemplars).read_text(encoding="utf-8")) if exemplars else []
    rows = [{"card": c, "persona": bank.get(who[c["axis_card_id"]]), "pack": packs[c["axis_card_id"]]} for c in cards]
    with open(folder / "messages.jsonl", "w", encoding="utf-8") as f:
        for b, batch in enumerate(make_batches(sorted(rows, key=lambda r: CFG["batching"]["weight"][r["card"]["length"]]), rng), 1):
            text = "Write one record per item below, in order.\n\n" + "\n".join(item_text(r["card"], r["persona"], r["pack"]) for r in batch)
            if pool:
                fmts = {r["card"]["fmt"] for r in batch}
                near = [e for e in pool if e.get("fmt") in fmts] or pool
                pick = rng.sample(near, min(int(per_request), len(near)))
                text += "\n### Exemplars (tone and tagging reference only)\n" + json.dumps(
                    [{k: e[k] for k in ("axis_card_id", "persona_id", "tagged_text", "attrs", "persona") if k in e} for e in pick],
                    ensure_ascii=False, indent=1) + "\n"
            f.write(json.dumps({"custom_id": f"{folder.name}-{b:05d}", "axis_card_ids": [r["card"]["axis_card_id"] for r in batch],
                                "user_message": text}, ensure_ascii=False) + "\n")
    print(f"wrote {b} request messages to {folder / 'messages.jsonl'}" + ("" if pool else " (no exemplars given)"))


def cmd_selftest():
    bad = []
    scs = load_scenarios()
    bad += check_scenarios(scs)
    bank = build_bank(2000, 99)
    bad += [e for p in bank for e in check_persona(p)] + check_households(bank)
    if build_bank(50, 5) != build_bank(50, 5):
        bad.append("persona bank is not deterministic")
    vals = [p["values"][k] for p in bank for k in ("PHONE", "NATIONAL_ID", "BANK_ACCOUNT", "TAX_CODE", "CARD_NUMBER", "CARD_NUMBER_INTL") if k in p["values"]]
    if len(vals) != len(set(vals)):
        bad.append("identifier reused across personas")
    env = lambda h: {**os.environ, "PYTHONHASHSEED": h}
    digests = {subprocess.run([sys.executable, __file__, "digest"], capture_output=True, text=True, env=env(h)).stdout for h in ("1", "2")}
    if len(digests) != 1 or "" in digests:
        bad.append("sampling is not reproducible across processes")
    fit = collections.Counter()
    for split, n in (("train", 600), ("test", 150), ("test_ood", 90)):
        rng = random.Random(split)
        cards, S, notes = sample_cards(n, split, rng, scs, "ac-t")
        rows = assemble(cards, bank, rng, lambda c: split)
        for r in rows:
            c, p = r["card"], r["persona"]
            held = uses_holdout(c)
            if not compatible(c):
                bad.append(f"{split}: incompatible card {c['axis_card_id']}")
            if (split == "test_ood") != held:
                bad.append(f"{split}: holdout rule broken on {c['axis_card_id']}")
            if (c["density"] == "zero") != (not c["labels_required"]) or (c["address_era"] != "na") != ("ADDRESS" in c["labels_required"]):
                bad.append(f"{split}: label rules broken on {c['axis_card_id']}")
            if p and p["split"] != split:
                bad.append(f"{split}: persona from another split on {c['axis_card_id']}")
            if p and r["scenario"].get("collision") and p["name"].split()[-1] != r["scenario"]["collision"]["given"]:
                bad.append(f"{split}: collision persona mismatch on {c['axis_card_id']}")
            if p:  # the pack must satisfy the same check the converter applies to model output
                for label in c["labels_required"]:  # a minor's missing identifiers come from the parent
                    if label in V.STRUCTURED and label not in r["pack"] and not any(label in o for o in r["pack"].get("OTHER_PEOPLE", [])):
                        bad.append(f"{split}: pack lacks {label} on {c['axis_card_id']}")
                if AGE(p) < 15 and not any(o["relation"] == "parent" for o in r["pack"].get("OTHER_PEOPLE", [])):
                    bad.append(f"{split}: child persona without a parent in the pack on {c['axis_card_id']}")
                for rel, q, linked in r["others"]:
                    fit["family"] += linked or rel in KIN
                    fit["linked"] += linked
                    if q["split"] != split:
                        bad.append(f"{split}: second person from another split on {c['axis_card_id']}")
            if c["density"] != "zero" and c["num_fmt"] != "plain" and not any(l in FORMATTABLE for l in c["labels_required"]):
                bad.append(f"{split}: number format without a numeric label on {c['axis_card_id']}")
            if c["density"] != "zero" and c["num_fmt"] == "mixed" and sum(l in FORMATTABLE for l in c["labels_required"]) < 2:
                bad.append(f"{split}: num_fmt=mixed with fewer than 2 numeric labels on {c['axis_card_id']}")
            if r["scenario"].get("collision"):
                ck = collision_neg_kind(r["scenario"])
                if ck not in c["negatives_required"]:
                    bad.append(f"{split}: collision card lacks {ck} in negatives_required on {c['axis_card_id']}")
                if c["code_switch"] == "english_carrier" and ck == "name_as_word":
                    bad.append(f"{split}: english_carrier paired with name_as_word collision on {c['axis_card_id']}")
            if p and c["density"] == "single" and AGE(p) >= 18 and r["pack"].get("OTHER_PEOPLE"):
                bad.append(f"{split}: density=single adult card has OTHER_PEOPLE on {c['axis_card_id']}")
            if p:
                age, gender, _ = role_hint(r["scenario"], c)
                fit["n"] += 1
                fit["gender"] += bool(gender and p["gender"] != gender and not r["scenario"].get("collision"))
                fit["age"] += bool(age and not age[0] <= YEAR - p["birth_year"] <= age[1])
                ids = [p["persona_id"]] + [o["name"] for o in r["pack"].get("OTHER_PEOPLE", [])]
                for o in r["pack"].get("OTHER_PEOPLE", []):
                    for k, val in o.items():
                        if k in V.STRUCTURED and V.value_error(k, V.auto_normalize(k, val) or val):
                            bad.append(f"{split}: invalid {k} for another person on {c['axis_card_id']}")
                if len(ids) != len(set(ids)) or p["name"] in ids[1:]:
                    bad.append(f"{split}: the same person twice on {c['axis_card_id']}")
        if len(rows) != n:
            bad.append(f"{split}: asked for {n} cards, got {len(rows)}")
    if fit["gender"] or fit["age"] > 0.05 * fit["n"]:  # small splits cannot always supply the right age for a collision name
        bad.append(f"persona does not fit the scenario's role: gender {fit['gender']}, age {fit['age']} of {fit['n']}")
    for b in bad[:30]:
        print("FAIL", b)
    print(f"assets selftest: {len(scs)} scenarios, 2000 personas, 840 cards checked; {len(bad)} problems "
          f"(persona outside the scenario's age range on {fit['age']} of {fit['n']} cards; "
          f"family roles filled by a real relative: {fit['linked']} of {fit['family']})")
    sys.exit(1 if bad else 0)


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    cmd = argv[1]
    opts = dict(a.lstrip("-").split("=", 1) for a in argv[2:] if a.startswith("--") and "=" in a)
    pos = [a for a in argv[2:] if not a.startswith("--")]
    if cmd == "check-scenarios":
        errs = check_scenarios(load_scenarios())
        print("\n".join(errs) or "scenario bank ok")
        sys.exit(1 if errs else 0)
    elif cmd == "personas":
        cmd_personas(**opts)
    elif cmd == "seed-plan":
        cmd_seed_plan(**opts)
    elif cmd == "sample":
        cmd_sample(opts.pop("n"), opts.pop("split"), opts.pop("out"), **opts)
    elif cmd == "batches":
        cmd_batches(pos[0], opts.get("exemplars"), opts.get("per-request", 3))
    elif cmd == "digest":  # used by selftest: the same seed must give the same plan in any process
        rng = random.Random(3)
        cards, _, _ = sample_cards(120, None, rng, load_scenarios(), "ac-d", seed_mode=True)
        rows = assemble(cards, build_bank(300, 4), rng, lambda c: "train")
        blob = json.dumps([[r["card"], r["pack"]] for r in rows], ensure_ascii=False, sort_keys=True)
        print(hashlib.sha256(blob.encode()).hexdigest())
    elif cmd == "selftest":
        cmd_selftest()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
