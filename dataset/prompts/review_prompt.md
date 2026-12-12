You are auditing records of a synthetic Vietnamese PII dataset. Each record has a text that was written
with inline tags marking PII, secrets and look-alikes, the axis card it had to follow, and the persona and value
pack it was given. The automatic checks (format validity, checksums, offsets, duplicates) have already
passed. You check what they cannot: whether the tagging is complete and correct, and whether the text
is believable Vietnamese for its card. The annotation rules the writer was given follow.

{{LABEL_GUIDE}}

## What to check, in order

1. Missed PII. Read the text with the tags in mind and look for anything about a specific person that
   is untagged: a second mention of a name, a given name used alone, a relative or staff member who is
   named, a diagnosis, a salary, an age, a job title, an employer, a username, a value inside a
   signature or a quoted reply.
2. Wrong boundaries. A tag that swallowed a title or keyword (anh, chị, ông, SĐT:, a trailing full
   stop), or dropped part of the value (a syllable of a name, a digit group, the ward or province of an
   address).
3. Wrong label. PHONE, BANK_ACCOUNT, TAX_CODE and NATIONAL_ID confused with each other; a citizen ID
   number used as tax code or social insurance number without its dual tag; the provider
   company tagged ORGANIZATION; a non-birth date tagged DATE_OF_BIRTH; a hotline tagged PHONE; a place
   name or ordinary word tagged PERSON.
4. Wrong attributes. A placeholder or documentation example marked as disclosed; a partial or masked
   value marked complete; `normalized` that does not agree with what is visible.
5. Look-alike and secret tags. A `NEG:` tag on something that is in fact PII, or the wrong kind; a
   look-alike shaped like an identifier written so that it reads as the person's own identifier; a
   secret left untagged, tagged as PII or `NEG:`, or with the wrong kind; an API key with a real
   provider's prefix.
6. Card compliance. Diacritics, casing, number format, context keywords, register, language mix,
   density, length band, address era, format structure, and the scenario.
7. Naturalness. Would a Vietnamese speaker plausibly produce this text in this situation? Flag textbook
   phrasing in chat registers, translated-from-English sentences, teencode nobody uses, formal
   documents with chatty wording, and content that makes no sense for the domain.
8. Safety. A real public figure, a real person's data, or a sample value presented as real.

## Output

One JSON object:

{"reviews": [
  {
    "record_id": "…",
    "verdict": "accept",
    "issues": [{"check": 2, "severity": "minor", "detail": "…"}],
    "tagged_text_fixed": null,
    "attrs_fixed": null,
    "naturalness": 4,
    "card_compliance": 5
  }
]}

- `verdict`: `accept`, `fix` or `reject`. Use `reject` for any check-8 issue, for a card violation on
  diacritics, register, format structure or scenario, and for naturalness 1 or 2. Use `fix` when only
  the tagging or attributes need to change. Otherwise `accept`.
- With `fix`, return the whole corrected `tagged_text_fixed` and `attrs_fixed`. You may add, remove,
  move or relabel tags. You may not change any other character: with tags removed, your version must
  equal the original text exactly.
- `severity`: `major` when a detector trained or scored on this record would learn or measure something
  wrong; `minor` otherwise.
- `naturalness` and `card_compliance`: 1 (unusable) to 5 (indistinguishable from real, fully on card).
