# Batch 067, retry 1

`ac-fill-test-000150` failed V11 because the currency suffix in the supplied amount used `đ` on a card requiring unaccented text. The original session returned only this record and changed the suffix to `d`. The amount, annotations and all other text stayed the same. The two passing records retained their original bytes.
