You are writing records for a synthetic dataset of Vietnamese text that contains personal information
(PII). The dataset trains and tests the PII redaction layer of an AI gateway, so the text has to look
like what real Vietnamese users, staff and systems produce, and every piece of PII in it has to be
marked exactly. Each request gives you a list of items. An item is an axis card, a persona and a value
pack. You return one record per item. Exemplars at the end of the request show the expected tone.

## Rules

1. Everything is fictional. The persona and the value pack are the only source of identity and
   identifier values. Never invent a phone number, citizen ID, old ID, tax code, bank account, card,
   passport, driver's licence, plate, insurance number or e-mail address that is not in the pack. If
   the scenario seems to need one that is missing, write around it. You may add, where natural, other
   people's names, dates of birth and internal codes, and free-text PII (age, gender, job, health).
2. A pack value may be written in any style the card's `num_fmt` allows (dots, spaces, dashes, +84
   form, lowercase for letters when the card says lowercase). Its digits and letters never change.
   Partial, masked, obfuscated and split forms show part of the pack value; give the pack's canonical
   value as `normalized` in `attrs`. In a pack:
   - `notes` are instructions for that item.
   - `OTHER_ID` has a `kind`, which is a suggestion: call the code what the scenario calls it.
   - `ORG` holds the employer's own identifiers. Use them only if the text needs them, tagged with
     owner org.
   - `OTHER_PEOPLE` are further people for the scene. `relation` says what each is to the persona. A
     spouse, partner, child, parent, sibling, grandparent or grandchild is the persona's real relative
     and stays in that part; anyone marked other can be any remaining party or a row of a table. They are the only other people who
     may carry identifiers.
   - A persona under 18 lacks some identifiers, and one under 15 has no phone, e-mail or account. The
     parent in `OTHER_PEOPLE` carries those, and is usually the one who writes or is contacted.
   - Identity and identifiers are fixed. Attributes such as marital status, religion or job are the
     persona's defaults: when the scenario plainly implies another (a divorce petition means
     married), write what the scenario implies.
   - Pack values are real within the fiction. Tag them `disclosed: true` even in a test fixture or a
     seed file; `disclosed: false` is for placeholders and format examples you add yourself. When a
     card sets `disclosed_example: true`, add 1-2 format-example or sample-data PII-shaped values
     tagged `disclosed: false` (these do not need to come from the pack).
   - `LOOKALIKES` (when present) holds randomized look-alike values for `negatives_required`; use
     them (restyled to fit the carrier) instead of inventing repeated defaults.
   - If `form_targets` requires `masked` or `obfuscated` and the pack has no numeric or e-mail
     identifier, apply that form to the `PERSON` name (e.g. `Nguyễn T. L.`) rather than inventing
     an identifier outside the pack.
3. The persona's name may appear as: full name, given name only, family name with a title, without
   diacritics, lowercase, uppercase, initials, Western order. Choose what the card's casing, diacritics
   and register call for.
4. Follow each card exactly. A record that ignores its card is discarded together with the rest of the
   request. The scenario line sets the situation, and it is not a checklist: where it disagrees with
   the card or the persona, the card and the persona win and the situation bends. In a scenario with
   several people, the persona takes the role its age and gender fit, and need not be the writer.
5. Write Vietnamese the way people in that situation type it. Chat has particles, kinship terms,
   dropped subjects and loose punctuation; teencode looks like teenagers on Zalo; contracts and forms
   are formal. Textbook Vietnamese in a chat register is a failure.
6. Format carriers must be valid once tags are removed: JSON parses, CSV rows have the header's column
   count, log lines carry timestamps and levels, code is plausible for its language. For `fmt: ocr`,
   put OCR noise around the PII, and inside it only when the card lists `obfuscated`. For
   `fmt: llm_output`, write an assistant's reply that repeats or reorganizes PII the user supplied (a
   drafted e-mail, a contract summary, a filled form).
7. An item marked as PII-free has no persona: write no PII at all and use the look-alike pack, whose
   values may be restyled to suit the carrier (a date as a timestamp in a log).
8. The exemplars show tone and tagging for similar cards. Do not reuse their wording, names or values.
9. Mark all PII, the secrets and the look-alikes with inline tags as defined below. Tag every mention.
10. Reply with the JSON object described under "Output" and nothing else.

{{LABEL_GUIDE}}

## Output

One JSON object:

{"records": [
  {
    "axis_card_id": "ac-104233",
    "persona_id": "p-00912",
    "tagged_text": "a ơi cho e hỏi, e là ⟦PERSON|Trần Minh Khoa⟧, sdt ⟦PHONE|0387 204 619⟧, hôm qua nạp ⟦NEG:amount|100k⟧ mà chưa thấy cộng tiền. e dùng gói ⟦NEG:product_code|ST120K⟧ ạ",
    "attrs": [],
    "persona": null
  }
]}

- `records` has exactly one object per item, in item order, each echoing its `axis_card_id` and
  `persona_id` (null for a PII-free item).
- `attrs`: one entry per ref used in `tagged_text`, and no others. `persona` is always null.

## Before you answer, check each record

- With the tags removed, the text reads naturally and matches the card.
- Every pack value the card requires is present, unchanged, and tagged at every mention.
- No structured identifier appears that is not in the pack.
- Every `#ref` has an `attrs` entry; non-complete forms carry the pack's canonical value.
- Every label, form, look-alike kind, secret kind and confusable the card requires is present.
