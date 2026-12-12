# Open flags, re-tag run `fable/topup2`

3 open flags on 3 of 52 records; 0 dismissed and 0 marked ambiguous by rule (in flags.jsonl). Writers are not shown here. In each context, Fable's span is in «…» and the stored one in ⟪…⟫.

Record a verdict: `python3 dataset/tools/retag.py verdict fable/topup2 <flag>=label_error|fable_error|unclear`. A label error is fixed in `dataset/review/label_fixes.jsonl` (guideline §11, step 4).

## r037 · `ac-topup2-test-000043` · test

- `r037-01` **attribute**: Fable PHONE `0836 725 491` (complete, person, disclosed); stored PHONE `0836 725 491` (complete, person, not disclosed)
  > … hai lần. Khi tái hiện lỗi, có thể sử dụng dữ liệu đơn hàng giả lập với SĐT mẫu ⟪«0836 725 491»⟫. ⏎  ⏎ Ngoài ra, nhật ký đã in trực tiếp khóa API của môi trường thử nghiệm: vkt_tes…

## r047 · `ac-topup2-test-000008` · test

- `r047-01` **label** — stored as a label outside Layer 1: Fable BANK_ACCOUNT `0769.641.4976` (complete, person, disclosed); stored OTHER_ID `0769.641.4976` (complete, person, disclosed)
  > …9', '222.66.204.77', '59/23/15 Bạch Đằng, phường Bình Thạnh, TP. Hồ Chí Minh', '⟪«0769.641.4976»⟫'); ⏎ 2026-08-14 09:16:43 DEBUG SQL INSERT INTO hop_dong_thue_mau VALUES ('HD-T8-6…

## r052 · `ac-topup2-test-000009` · test

- `r052-01` **kind** — stored as PII: Fable SECRET:otp `780380`; stored DEVICE_ID `780380` (partial, person, disclosed)
  > …au": "hd2026343246", ⏎   "du_lieu_doi_soat": { ⏎     "f1": "0376***476", ⏎     "f2": "⟪«780380»⟫", ⏎     "f3": "222.153.188.155", ⏎     "f4": "tquang.tran@gmail.com" ⏎   }, ⏎   "ket_qu…
