# Astra fill wave runbook

Launch prompt: `Launch Astra fill wave <N>. Follow dataset/seed/ASTRA_RUNBOOK.md.`

Read this file and nothing else before you start. It stands in for `WAVE_PLAN.md`, `README.md`, earlier wave reports, run folders in `/tmp` and the tools' source: each command below prints what the next step needs. Read a source file only when a command fails, and then only the lines its error names. Every tool call resends the whole conversation, so each extra read or check costs the full context again; that is what made waves 6–12 grow from 41 to 62 calls and from 2.75M to 5.05M tokens.

## Waves left

| Wave | Batches | Cards | Split |
|---|---|---:|---|
| 15 | `086`–`097` | 36 | test |
| 16 | `098`–`109` | 35 | test (`098`–`101`), test_ood (`102`–`109`); completes test |
| 17 | `110`–`120` | 33 | test_ood; completes test_ood |

Waves 6–14 ran seven batches. With this tool a batch costs 3–5 points of the five-hour balance instead of 4–13, so from Wave 15 a wave is 11–12 batches, one window each: it needs an opening balance of about 77%.

## Steps

Run every command from the repository root as `python3 dataset/tools/astra_wave.py <command>`. `preflight`, `run` and `retry` read the shared five-hour balance and start Codex sessions, so they need network access (escalated permissions). `review`, `notes` and `close` need none.

1. **`preflight <first> <last>`** prints the balance, the reset time, the allowance, the expected cost per batch, the opening balance the wave needs and its `next:` line. If `next:` says stop, the wave does not fit in this window: report the balance, the balance needed and the reset time, and stop without starting `run`. The user relaunches the wave after the reset.
2. **`run <first> <last>`**, in the background. For each batch it checks the quota, starts a fresh `gpt-6.2-astra` session at `xhigh` with the rendered prompt, runs `wave_check.py check`, confirms the session log, records the balance and audits the records. It prints a few lines per batch. It exits 0 when the range is done, 2 at the first batch that needs review, and 3 at a quota hold. At a hold, finish the notes of the batches already closed, report which batches closed and the reset time, and stop; write no wave report yet. A relaunch of the same wave runs `preflight` and `run` over the whole range again: closed batches are skipped, and a batch with a notes file is already reviewed.
3. **Review each batch as `run` closes it.** `review <n>` prints each card's axes, persona, tagged text, spans and pack. Then `notes <n> <card>=<note> ...` writes the batch's reviewer notes, one note per card: what the PII is, which strings are look-alikes or secrets, and anything a human reviewer should check against the card or pack. Use one `review` call and one `notes` call per batch, sent in the same turn as your next wait on `run` where the tool allows it. When nothing is ready to review, wait on `run` with the longest yield the tool allows; do not poll with short waits or run commands to pass the time.
4. **When `run` stops with exit 2:**
   - **Fatal line (`F …`):** run `retry <n> <card> "<the fatal line>. <a one-sentence fix>"`. It resumes the batch's own session, merges the corrected record and checks the batch again. Then write `retries/astra_fill_<n>_r<k>.notes.md`, one paragraph on what failed and what changed, and continue with `run <n+1> <last>`. After two failed retries of the same batch, stop and report it (`WAVE_PLAN.md` §10.5); the user plans a rerun or a replacement.
   - **Warning (`W …`) or `PROBLEM` line only:** check it against the record printed by `review <n>`. If it is benign, explain it in the batch's notes and in the report, then continue with `run <n+1> <last>`. If it is a real error, retry as above.
5. **`close <first> <last>`**, once, after the last batch. It prints every fact the report needs: the wave check, audit totals, a rebuild of `astra_fill_001`–`<last>` from raw JSON with any new warnings, structured values shared with other personas across the release, release counts, the coverage projection and the balance table.
6. Write the report, update the docs, and stop. Do not commit.

## The checks are fixed

The checks are the ones `astra_wave.py` runs. Do not write scripts or add checks during a wave. If you think something goes unchecked, add a **Suggested checks** section at the end of the report; the user decides whether it goes into `astra_wave.py`. Do not create an `AGENTS.md`: Codex would load it into the generator sessions as well.

## Report

Write `wave_report.md` in the folder of the wave's last batch; the links in `close`'s table are relative to that folder. If the file already holds another wave, add a `## Astra fill wave <N>` section; otherwise start it with `# Astra fill wave <N>`. Keep it under about 40 lines besides the balance table, and don't repeat earlier waves.

1. One paragraph: the records and batches, the split, the date, how many passed first time, the retries, the final warnings, and "Review is pending (guideline §11)."
2. The balance table from `close`.
3. One paragraph: a fresh session per batch on `gpt-6.2-astra` at `xhigh` with web search disabled; the session logs confirmed (or the `PROBLEM` lines); the balance at preflight and at the first launch; the largest drop in one batch.
4. `## Retry and review`, if anything was retried or flagged: one bullet each, with a link to the batch notes.
5. `## Annotation checks`, from `close`'s audit line.
6. `## Corpus checks`: the rebuild and its warnings (unchanged or new), shared structured values, the fill count and Astra records by split, and the coverage projection.
7. `## Suggested checks`, if any.

## Docs to update

Change these lines and nothing else. Find them with:

```bash
rg -n '^\| 1b Fill' README.md
```

```bash
rg -n '^\| Fill waves \||^Astra is the critical path|^\| \*\*Wave <N>\*\* \||^\| \*\*Total\*\* \| \*\*`astra_fill_001' dataset/seed/WAVE_PLAN.md
```

- `README.md`, `| 1b Fill |` row: the fill count (`<fill>/959`, from `close`), the Astra count (`Astra <n>/359`), `astra_fill_<last>` and the waves still pending. After Wave 17: `Astra 359/359 done YYYY-MM-DD`.
- `WAVE_PLAN.md` §10, `| Fill waves |` row: `Astra <n> / 359 done through astra_fill_<last> (YYYY-MM-DD).` and the pending range after it.
- `WAVE_PLAN.md` §10.4: the sentence "Astra is the critical path. After `astra_fill_<last>`, … batches remain in …" (after Wave 17: "Astra is done"); the wave's row, with Status `Done YYYY-MM-DD. [Wave <N> report](../../AstraYYYYMMDD/wave_report.md)`, Pass / Total, and Notes of one sentence of at most 25 words; and the Total row.
- This file's `Waves left` table: delete the wave's row.

The details belong in the wave report, not in `WAVE_PLAN.md`: every later session that opens that file reads them again.
