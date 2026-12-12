# Open flags, re-tag run `fable/full`

5 open flags on 5 of 220 records; 5 dismissed and 2 marked ambiguous by rule (in flags.jsonl). Writers are not shown here. In each context, Fable's span is in «…» and the stored one in ⟪…⟫.

Record a verdict: `python3 dataset/tools/retag.py verdict fable/full <flag>=label_error|fable_error|unclear`. A label error is fixed in `dataset/review/label_fixes.jsonl` (guideline §11, step 4).

## r047 · `ac-fill-testood-000078` · test_ood

- `r047-01` **attribute**: Fable PHONE `036-827-4195` (complete, person, disclosed); stored PHONE `036-827-4195` (complete, person, not disclosed)
  > …445619 ⏎     Mã đặt chỗ: LH18476239 ⏎     Mã hóa đơn: 0875732982 ⏎     Số điện thoại: ⟪«036-827-4195»⟫

## r052 · `ac-fill-test-000307` · test

- `r052-02` **label**: Fable OLD_NATIONAL_ID `498 697 457` (complete, person, disclosed); stored BANK_ACCOUNT `498 697 457` (complete, person, disclosed)
  > …dc hok, mk chep nguyen dong cua mk qua ne ⏎ Phan Phuong Trang | 079 199 194 835 | ⟪«498 697 457»⟫ ⏎ Mk nhan lam trang web le cho khach, ca nam khach ck vo day tong cong 86 450 000…

## r135 · `ac-fill-test-000091` · test

- `r135-01` **label**: Fable PHONE `0760931118` (complete, person, disclosed); stored BANK_ACCOUNT+PHONE `0760931118` (complete, person, disclosed)
  > 28/05/2024 ví.chuyển_tiền đầu_vào={"từ":"⟪«0760931118»⟫","đến":"46515399777981","f3":"14.107.97.244","f4":"sgw_Dvs85StcAMzugVVUs8vLo0rS…

## r208 · `ac-fill-testood-000019` · test_ood

- `r208-01` **attribute**: Fable PHONE `0936827145` (complete, person, disclosed); stored PHONE `0936827145` (complete, person, not disclosed)
  > # Dữ liệu kiểm thử cổng thanh toán ⏎ mẫu = { ⏎     "Số điện thoại mẫu": "⟪«0936827145»⟫", ⏎     "Họ tên": "<họ tên>", ⏎     "Mã OTP": "446454", ⏎     "Mã giao dịch": "GD2026…

## r215 · `ac-fill-testood-000007` · test_ood

- `r215-01` **label**: Fable NATIONAL_ID `010 145 717 545` (complete, person, disclosed); stored DRIVER_LICENSE `010 145 717 545` (complete, person, disclosed)
  > …Đã nhận biên bản tai nạn xe máy tại Thái Bình. ⏎ Supporting docurnent  |  page 02 ⏎ ⟪«010 145 717 545»⟫ ⏎ Mã sản phẩm: LH1521442 ⏎ The original was returned after scanning.
