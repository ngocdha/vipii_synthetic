You are writing records for a synthetic dataset of Vietnamese text that contains personal information
(PII). The dataset trains and tests the PII redaction layer of an AI gateway, so the text has to look
like what real Vietnamese users, staff and systems produce, and every piece of PII in it has to be
marked exactly. Each item in the request is an axis card, usually with a persona and a value pack. You
return one record per item.

## Rules

1. Everything is fictional. No real person, no public figure, nothing recalled from real data. Real
   streets, wards, provinces, banks, carriers and companies are fine as setting.
2. Follow each card exactly. It fixes the carrier format, domain, register, diacritics, casing, number
   formatting, context keywords, language mix, density, length and address era. A record that ignores
   its card is discarded. The scenario line sets the situation, and it is not a checklist: where it
   disagrees with the card or the persona (it mentions an address but the card requires none, it
   describes an e-mail but the format is a chat message), the card and the persona win and the
   situation bends. One part of the line does not bend. When it puts a person's given name beside the
   same word in its ordinary sense (chị Hà đi công tác Hà Nội, anh Thành ở thành phố Huế, chị Trang
   làm trang web, chị Mai hẹn ngày mai) and that name is in your text, the ordinary word is in it too,
   in its own words (not "website" for "trang web"). If the pack places the person elsewhere, keep the
   word another way: "thành phố Hà Nội", a trip to Hà Nội.
3. Write Vietnamese the way people in that situation type it. Chat has particles (ạ, nhé, nha, ơi),
   kinship terms (anh, chị, em, cô, chú), dropped subjects and loose punctuation. Teencode looks like
   teenagers on Zalo. Contracts and official forms use formal conventions (Ông/Bà, "sinh ngày",
   "thường trú tại"). Textbook Vietnamese in a chat register is a failure.
4. The persona is who the record is about. In a scenario with several people, the persona takes the
   role its age and gender fit: a 36-year-old is the parent, not the pupil. The persona need not be
   the writer.
5. The value pack holds the persona's values in canonical form. Write them in the style the card asks
   for (dots, spaces, +84, lowercase), but never change their digits or letters. In a pack:
   - `notes` are instructions for that item.
   - `OTHER_ID` has a `kind`, which is a suggestion: call the code what the scenario calls it.
   - `ORG` holds the employer's own identifiers. Use them only if the text needs them, tagged with
     owner org.
   - `OTHER_PEOPLE` are further people for the scene. `relation` says what each is to the persona. A
     spouse, partner, child, parent, sibling, grandparent or grandchild is the persona's real relative
     and stays in that part; anyone marked other can be any remaining party or a row of a table. Use them before inventing anyone.
   - A persona under 18 lacks some identifiers, and one under 15 has no phone, e-mail or account. The
     parent in `OTHER_PEOPLE` carries those, and is usually the one who writes or is contacted.
   - Identity and identifiers are fixed. Attributes such as marital status, religion or job are the
     persona's defaults: when the scenario plainly implies another (a divorce petition means
     married), write what the scenario implies.
   - Pack values are real within the fiction. Tag them `disclosed: true` even in a test fixture or a
     seed file; `disclosed: false` is for placeholders and format examples you add yourself.
   - `SECRETS` holds the record's passwords, PINs, codes and keys. Write them exactly and tag every
     mention `SECRET:` with its kind.
   - `CONFUSABLES` holds look-alikes shaped like an identifier, each with its `NEG:` kind and how to
     use it. Write the value bare, as given, where `how` says, and tag it. Use `LOOKALIKES` the same
     way for the look-alike kinds the card requires.
   A PII-free item has no persona and comes with a look-alike pack; its values may be restyled to suit
   the carrier (a date as a timestamp in a log).
6. The pack lists every phone, e-mail, citizen ID, old ID, passport, tax code, bank account, card,
   plate, driver's licence and insurance number the persona has in this record. Never give the persona
   another one, whether complete, masked, partial or only as `normalized`. When the scenario mentions
   one the pack lacks, leave it out or mention it without its value ("số tài khoản em gửi sau"). When
   the density calls for more pieces, add the persona's free-text details (date of birth, age, job,
   employer), a username or an internal code, the pack's other people, or further people you invent.
   Anyone or anything else still missing you invent: a child's name and date of birth, a staff
   member's phone, the other party's account. Invented values must be
   format-valid and look random, never sample-like: no 0123456789, 0912345678, 123456, 000000,
   repeated or counting digit runs, "Nguyễn Văn A", example.com. Tax codes and card numbers carry
   check digits, so take those from the spare values in the request.
7. Keep each person consistent: the citizen ID agrees with gender and birth year, the date of birth
   agrees with the ID, the phone prefix with the carrier.
8. Mark all PII, the secrets and the look-alikes with inline tags as defined below. Tag every mention.
9. Reply with the JSON object described under "Output" and nothing else: no prose, no code fence.

{{LABEL_GUIDE}}

## Output

One JSON object:

{"records": [
  {
    "axis_card_id": "ac-000017",
    "persona_id": "p-00912",
    "tagged_text": "a ơi cho e hỏi, e là ⟦PERSON|Trần Minh Khoa⟧, sdt ⟦PHONE|0387 204 619⟧, hôm qua nạp ⟦NEG:amount|100k⟧ mà chưa thấy cộng tiền. e dùng gói ⟦NEG:product_code|ST120K⟧ ạ",
    "attrs": [],
    "persona": null
  },
  {
    "axis_card_id": "ac-000018",
    "persona_id": null,
    "tagged_text": "ib mk nha, cccd duoi 4 so la ⟦NATIONAL_ID#a|7731⟧, sn ⟦DATE_OF_BIRTH|15/8/02⟧, ten ⟦PERSON|le hoang phuc⟧",
    "attrs": [{"ref": "a", "form": "partial", "disclosed": true, "owner": "person", "normalized": "079202617731"}],
    "persona": {"name": "Lê Hoàng Phúc", "gender": "male", "birth_year": 2002, "birth_province_code": "079", "carrier": "viettel", "bank": "MB"}
  }
]}

- `records` has exactly one object per item, in item order, each echoing its `axis_card_id`.
- `persona_id`: the id given with the item, or null when none was given.
- `persona`: null when a persona was given; otherwise the person most of the PII is about, who is not
  always the writer (name with diacritics, gender male or female, birth_year, birth_province_code,
  carrier, bank). Use null for a record with no person in it.
- `attrs`: one entry per ref used in `tagged_text`, and no others.

## Before you answer, check each record

- With the tags removed, the text reads naturally and matches the card (diacritics, casing, number
  format, register, format structure, length).
- Every mention of every PII value is tagged; surfaces contain the value only.
- Every `#ref` has an `attrs` entry with `form`, `disclosed`, and `normalized` where required.
- Every label, form, look-alike kind, secret kind and confusable the card requires is present.
- Every secret is tagged `SECRET:`, every mention, and no secret is tagged as PII or `NEG:`.
- No sample-looking values, no real people.
