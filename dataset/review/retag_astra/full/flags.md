# Open flags, re-tag run `full`

56 open flags on 26 of 1029 records; 14 dismissed and 1 marked ambiguous by rule (in flags.jsonl). Writers are not shown here. In each context, Astra's span is in «…» and the stored one in ⟪…⟫.

Record a verdict: `python3 dataset/tools/astra_retag.py verdict full <flag>=label_error|astra_error|unclear`. A label error is fixed in `dataset/review/label_fixes.jsonl` (guideline §11, step 4).

## r0030 · `ac-seed-000223` · test_ood

- `r0030-01` **attribute**: Astra PHONE `0960352987` (complete, person, not disclosed); stored PHONE `0960352987` (complete, person, disclosed)
  > …name": "châu triết", ⏎         "subscriber_id": "hni989800146", ⏎         "phone": "⟪«0960352987»⟫", ⏎         "device_imei": "865952066115425", ⏎         "username": "triet6925", ⏎   …
- `r0030-02` **attribute**: Astra PHONE `0960352987` (complete, person, not disclosed); stored PHONE `0960352987` (complete, person, disclosed)
  > …criber verification: ⏎ # req_id=swap-20260514-0192 time=2026-05-14 08:15:22 phone=⟪«0960352987»⟫ imei=865952066115425 ip=118.232.163.135 otp=482917 ⏎ if __name__ == "__main__": ⏎  …
- `r0030-03` **attribute**: Astra EMAIL `triet.chau31@gmail.com` (complete, person, not disclosed); stored EMAIL `triet.chau31@gmail.com` (complete, person, disclosed)
  > …ce_imei": "865952066115425", ⏎         "username": "triet6925", ⏎         "email": "⟪«triet.chau31@gmail.com»⟫", ⏎         "ip_address": "118.232.163.135", ⏎         "otp_code": "482917", ⏎       …
- `r0030-04` **attribute**: Astra IP_ADDRESS `118.232.163.135` (complete, person, not disclosed); stored IP_ADDRESS `118.232.163.135` (complete, person, disclosed)
  > … "triet6925", ⏎         "email": "triet.chau31@gmail.com", ⏎         "ip_address": "⟪«118.232.163.135»⟫", ⏎         "otp_code": "482917", ⏎         "audit_note": "khách hàng yêu cầu đổi s…
- `r0030-05` **attribute**: Astra IP_ADDRESS `118.232.163.135` (complete, person, not disclosed); stored IP_ADDRESS `118.232.163.135` (complete, person, disclosed)
  > …20260514-0192 time=2026-05-14 08:15:22 phone=0960352987 imei=865952066115425 ip=⟪«118.232.163.135»⟫ otp=482917 ⏎ if __name__ == "__main__": ⏎     for item in sim_swap_otp_events: ⏎     …
- `r0030-06` **attribute**: Astra PHONE `0982***261` (masked, person, not disclosed); stored PHONE `0982***261` (masked, person, disclosed)
  > …:19:07", ⏎         "subscriber_name": "khuong van long", ⏎         "phone_masked": "⟪«0982***261»⟫", ⏎         "device_imei_masked": "359644******551", ⏎         "username": "long704…
- `r0030-07` **attribute**: Astra EMAIL `lo***70@gmail.com` (masked, person, not disclosed); stored EMAIL `lo***70@gmail.com` (masked, person, disclosed)
  > …d": "359644******551", ⏎         "username": "long7046", ⏎         "email_masked": "⟪«lo***70@gmail.com»⟫", ⏎         "ip_address": "118.42.49.80", ⏎         "otp_code": "739054", ⏎         "…
- `r0030-08` **attribute**: Astra IP_ADDRESS `118.42.49.80` (complete, person, not disclosed); stored IP_ADDRESS `118.42.49.80` (complete, person, disclosed)
  > …"long7046", ⏎         "email_masked": "lo***70@gmail.com", ⏎         "ip_address": "⟪«118.42.49.80»⟫", ⏎         "otp_code": "739054", ⏎         "audit_note": "ban ghi da duoc che thon…
- `r0030-09` **attribute**: Astra PHONE `3734` (partial, person, not disclosed); stored PHONE `3734` (partial, person, disclosed)
  > …08:24:41", ⏎         "subscriber_name": "trần đình bình", ⏎         "phone_last4": "⟪«3734»⟫", ⏎         "device_imei_last6": "785250", ⏎         "username": "tranbinh.1995", ⏎  …
- `r0030-10` **attribute**: Astra EMAIL `tran.binh.95@proton.me` (complete, person, not disclosed); stored EMAIL `tran.binh.95@proton.me` (complete, person, disclosed)
  > …e_imei_last6": "785250", ⏎         "username": "tranbinh.1995", ⏎         "email": "⟪«tran.binh.95@proton.me»⟫", ⏎         "ip_address": "123.238.79.98", ⏎         "otp_code": "615283", ⏎         …
- `r0030-11` **attribute**: Astra IP_ADDRESS `123.238.79.98` (complete, person, not disclosed); stored IP_ADDRESS `123.238.79.98` (complete, person, disclosed)
  > …anbinh.1995", ⏎         "email": "tran.binh.95@proton.me", ⏎         "ip_address": "⟪«123.238.79.98»⟫", ⏎         "otp_code": "615283", ⏎         "audit_note": "partial verification rec…

## r0031 · `ac-fill-testood-000091` · test_ood

- `r0031-01` **attribute**: Astra PHONE `+84835431311` (complete, person, not disclosed); stored PHONE `+84835431311` (complete, person, disclosed)
  > …chu, chay sau khi migrate ⏎ INSERT INTO than_chu VALUES ⏎   (1, 'Nguyen Van Kien', '⟪«+84835431311»⟫', '8674934032', 'HD2026893589', '0351043925'), ⏎   (2, 'Phan Thinh', '+8436710625…
- `r0031-02` **attribute**: Astra TAX_CODE `8674934032` (complete, person, not disclosed); stored TAX_CODE `8674934032` (complete, person, disclosed)
  > …i migrate ⏎ INSERT INTO than_chu VALUES ⏎   (1, 'Nguyen Van Kien', '+84835431311', '⟪«8674934032»⟫', 'HD2026893589', '0351043925'), ⏎   (2, 'Phan Thinh', '+84367106257', NULL, 'HD2…
- `r0031-03` **attribute**: Astra PHONE `+84367106257` (complete, person, not disclosed); stored PHONE `+84367106257` (complete, person, disclosed)
  > …84835431311', '8674934032', 'HD2026893589', '0351043925'), ⏎   (2, 'Phan Thinh', '⟪«+84367106257»⟫', NULL, 'HD2026893604', NULL); ⏎ -- cot 5: so hop dong dich vu, cot 6: ma hoa don…

## r0057 · `ac-seed-000921` · test

- `r0057-01` **attribute**: Astra TAX_CODE `805-658-3492` (complete, org, disclosed); stored TAX_CODE `805-658-3492` (complete, person, disclosed)
  > { ⏎   "request_type": "xuất hóa đơn vat", ⏎   "ref": "dh-849203", ⏎   "f3": "⟪«805-658-3492»⟫", ⏎   "items": [ ⏎     { ⏎       "code": "in-l3210", ⏎       "name": "máy in laser đơn …

## r0100 · `ac-fill-testood-000120` · test_ood

- `r0100-01` **attribute**: Astra TAX_CODE `8710 630 917` (complete, person, not disclosed); stored TAX_CODE `8710 630 917` (complete, person, disclosed)
  > …thue ⏎ INSERT INTO cong_dan_seed (ma_so_thue, ma_giao_dich, so_bien_lai) ⏎ VALUES ('⟪«8710 630 917»⟫', '033317746374', 'HD2026729821');

## r0118 · `ac-topup-test-000009` · test

- `r0118-01` **label**: Astra NATIONAL_ID `011167017494` (complete, person, disclosed); stored DRIVER_LICENSE `011167017494` (complete, person, disclosed)
  > …i do. Chi gui luon de ben em xac minh va giu coc nha: Tran Thi Hang 19/07/1976, ⟪«011167017494»⟫/4356759575787158, 3 so mat sau 381. Tru coc vao cai duoi 7158 giup chi, xong ba…

## r0184 · `ac-seed-000205` · test_ood

- `r0184-01` **attribute**: Astra BANK_ACCOUNT `l82l.6842.3O997` (obfuscated, person, not disclosed); stored BANK_ACCOUNT `l82l.6842.3O997` (obfuscated, person, disclosed)
  > … "Nguyễn Văn Phú" ⏎ "Tên ĐN" = "phu.nguyen46" ⏎ "NH thụ hưởng" = "OCB" ⏎ "STK lỗi" = "⟪«l82l.6842.3O997»⟫" ⏎ "STK đúng" = "1821 6842 30997" ⏎ "trạng_thái_mã_NV_và_số_tiền" = "đã khớp bảng t…
- `r0184-02` **attribute**: Astra BANK_ACCOUNT `1821 6842 30997` (complete, person, not disclosed); stored BANK_ACCOUNT `1821 6842 30997` (complete, person, disclosed)
  > …hu.nguyen46" ⏎ "NH thụ hưởng" = "OCB" ⏎ "STK lỗi" = "l82l.6842.3O997" ⏎ "STK đúng" = "⟪«1821 6842 30997»⟫" ⏎ "trạng_thái_mã_NV_và_số_tiền" = "đã khớp bảng tổng hợp kỳ lương, tạm ẩn chi ti…
- `r0184-03` **attribute**: Astra BANK_ACCOUNT `19673051525883` (complete, person, not disclosed); stored BANK_ACCOUNT `19673051525883` (complete, person, disclosed)
  > …8/03/2026 16:44:08" ⏎ "Họ tên NV" = "Bùi Thị Sen" ⏎ "NH thụ hưởng" = "MSB" ⏎ "STK" = "⟪«19673051525883»⟫" ⏎ "trạng_thái_mã_NV_và_số_tiền" = "đã khớp bảng tổng hợp kỳ lương, tạm giữ lệnh …
- `r0184-04` **attribute**: Astra BANK_ACCOUNT `5883` (partial, person, not disclosed); stored BANK_ACCOUNT `5883` (partial, person, disclosed)
  > …en vì tài khoản tạm thời hạn chế ghi có. Hệ thống cảnh báo đã đánh dấu STK đuôi ⟪«5883»⟫ để cán bộ tiền lương liên hệ xác minh trước khi lập lệnh chi lại." ⏎  ⏎ ["quy_trình…

## r0186 · `ac-seed-000301` · test

- `r0186-01` **attribute**: Astra IP_ADDRESS `27.4.92.24` (complete, org, disclosed); stored IP_ADDRESS `27.4.92.24` (complete, person, disclosed)
  > …hàng: Nguyễn Thanh Lan | Bốn số cuối số điện thoại: 0839 | Địa chỉ IP máy quét: ⟪«27.4.92.24»⟫ | Tọa độ GPS: 20.9628, 106.9985 ⏎ [Thong bao] 2026-04-12 08:15:42 | Nguoi nhan: H…

## r0196 · `ac-fill-test-000138` · test

- `r0196-01` **attribute**: Astra NATIONAL_ID+TAX_CODE `001086292865` (complete, person, not disclosed); stored NATIONAL_ID+TAX_CODE `001086292865` (complete, person, disclosed)
  > stt,họ tên,mst,sđt,ghi chú ⏎ 1,hoàng văn khánh,⟪«001086292865»⟫,09xxxxxxxx,dữ liệu kiểm thử cổng dịch vụ công ⏎ 2,lê thành đạt,4 số cuối 4366,[sđ…
- `r0196-02` **attribute**: Astra TAX_CODE `4366` (partial, person, not disclosed); stored TAX_CODE `4366` (partial, person, disclosed)
  > …86292865,09xxxxxxxx,dữ liệu kiểm thử cổng dịch vụ công ⏎ 2,lê thành đạt,4 số cuối ⟪«4366»⟫,[sđt],kiểm thử trường hợp thiếu đầu mst ⏎ 3,<họ tên>,<mst>,[sđt],dòng mẫu khởi tạ…

## r0229 · `ac-seed-000533` · test

- `r0229-01` **attribute**: Astra TAX_CODE `834-688-0433` (complete, person, not disclosed); stored TAX_CODE `834-688-0433` (complete, person, disclosed)
  > …. ⏎ [2026-04-12T09:15:03Z] INFO Sample citizen row loaded; da ghi nhan ma so thue ⟪«834-688-0433»⟫, remaining test columns pending verification.

## r0251 · `ac-seed-000257` · test_ood

- `r0251-01` **attribute**: Astra NATIONAL_ID `048-198-309-650` (complete, person, not disclosed); stored NATIONAL_ID `048-198-309-650` (complete, person, disclosed)
  > …đồng bảo hiểm ⏎ seed_config = { ⏎     "mã hợp đồng": "BH-2026-841920", ⏎     "CCCD": "⟪«048-198-309-650»⟫", ⏎     "gói bảo hiểm": "Bảo hiểm chăm sóc sức khỏe", ⏎     "trạng thái": "Chờ kích…

## r0273 · `ac-fill-test-000152` · test

- `r0273-01` **attribute**: Astra IP_ADDRESS `10.14.82.37` (complete, org, disclosed); stored IP_ADDRESS `10.14.82.37` (complete, person, disclosed)
  > …i ip truy cap: 116.218.148.11 | tai khoan can bo: cb.tqbao | dia chi ip noi bo: ⟪«10.14.82.37»⟫ ⏎ ma khoa ket noi: vtk_live_rWbWYK1560YrL2SOzAwwBrCT ⏎  ⏎ đề nghị bộ phận kỹ thuật ki…

## r0297 · `ac-seed-000523` · test

- `r0297-01` **label** — stored as a label outside Layer 1: Astra NATIONAL_ID `8934021` (partial, person, disclosed); stored OTHER_ID `8934021` (partial, person, disclosed)
  > …ng quoc viet, phuong nghia do, ha noi, +84 818 010 359, my.ng****17@icloud.com, ⟪«8934021»⟫ (cai day la 7 so cuoi thoi mk ko nho het), them ca hang xom cung ky don la chi …

## r0321 · `ac-seed-000537` · test_ood

- `r0321-01` **attribute**: Astra PHONE `0875 924 561` (complete, person, not disclosed); stored PHONE `0875 924 561` (complete, person, disclosed)
  > …o_hiem = "nguyễn mai hà" ⏎ ho_va_ten_khong_dau = "nguyen mai ha" ⏎ so_dien_thoai = "⟪«0875 924 561»⟫" ⏎ dia_chi_thu_dien_tu = "nguyenmha09@gmail.com" ⏎ ten_dang_nhap = "nguyenha.1984" ⏎ …
- `r0321-02` **attribute**: Astra PHONE `0875 924 561` (complete, person, not disclosed); stored PHONE `0875 924 561` (complete, person, disclosed)
  > …tuyến gồm số điện thoại nhận tin và tổng đài hỗ trợ ⏎ chuoi_dinh_tuyen_lien_he = "⟪«0875 924 561»⟫/1900 545 486" ⏎  ⏎ [giao_dich_dong_phi] ⏎ so_hop_dong = "hd-bhnt-2025-604918" ⏎ ma_giao…
- `r0321-03` **attribute**: Astra PHONE `0875 924 561` (complete, person, not disclosed); stored PHONE `0875 924 561` (complete, person, disclosed)
  > …hợp đồng số hd-bhnt-2025-604918. thông tin liên hệ đã đăng ký gồm số điện thoại ⟪«0875 924 561»⟫ và địa chỉ thư điện tử nguyenmha09@gmail.com. quý khách có thể tra cứu biên lai…
- `r0321-04` **attribute**: Astra PHONE `0875 924 561` (complete, person, not disclosed); stored PHONE `0875 924 561` (complete, person, disclosed)
  > …n_ghi = "nk-gui-20250814-00831" ⏎ kenh_gui = "tin_nhan_di_dong" ⏎ nguoi_nhan_tin = "⟪«0875 924 561»⟫/nguyenha.1984" ⏎ so_hop_dong = "hd-bhnt-2025-604918" ⏎ ma_xac_thuc_otp = "492817" ⏎ t…
- `r0321-05` **attribute**: Astra EMAIL `nguyenmha09@gmail.com` (complete, person, not disclosed); stored EMAIL `nguyenmha09@gmail.com` (complete, person, disclosed)
  > …ong_dau = "nguyen mai ha" ⏎ so_dien_thoai = "0875 924 561" ⏎ dia_chi_thu_dien_tu = "⟪«nguyenmha09@gmail.com»⟫" ⏎ ten_dang_nhap = "nguyenha.1984" ⏎ # khóa đối soát ghép tên đăng nhập và địa chỉ …
- `r0321-06` **attribute**: Astra EMAIL `nguyenmha09@gmail.com` (complete, person, not disclosed); stored EMAIL `nguyenmha09@gmail.com` (complete, person, disclosed)
  > …p tên đăng nhập và địa chỉ thư điện tử ⏎ khoa_doi_soat_tai_khoan = "nguyenha.1984/⟪«nguyenmha09@gmail.com»⟫" ⏎ # chuỗi định tuyến gồm số điện thoại nhận tin và tổng đài hỗ trợ ⏎ chuoi_dinh_tu…
- `r0321-07` **attribute**: Astra EMAIL `nguyenmha09@gmail.com` (complete, person, not disclosed); stored EMAIL `nguyenmha09@gmail.com` (complete, person, disclosed)
  > …ng tin liên hệ đã đăng ký gồm số điện thoại 0875 924 561 và địa chỉ thư điện tử ⟪«nguyenmha09@gmail.com»⟫. quý khách có thể tra cứu biên lai bằng tên đăng nhập nguyenha.1984." ⏎  ⏎ [[nhat_k…
- `r0321-08` **attribute**: Astra EMAIL `nguyenmha09@gmail.com` (complete, person, not disclosed); stored EMAIL `nguyenmha09@gmail.com` (complete, person, disclosed)
  > …n_ghi = "nk-gui-20250814-00832" ⏎ kenh_gui = "thu_dien_tu" ⏎ dia_chi_thu_dien_tu = "⟪«nguyenmha09@gmail.com»⟫" ⏎ so_hop_dong = "hd-bhnt-2025-604918" ⏎ ma_xac_thuc_otp = "492817" ⏎ trang_thai_gui …

## r0336 · `ac-fill-test-000273` · test

- `r0336-01` **label**: Astra NATIONAL_ID `010252790321` (complete, person, disclosed); stored DRIVER_LICENSE `010252790321` (complete, person, disclosed)
  > … chính từ chối vì 205***569 không khớp. anh gửi bản thay thế để bổ sung. ⏎ khách: ⟪«010252790321»⟫ ⏎ nhân viên: anh nhắn thêm để cửa hàng báo khi có kết quả. ⏎ khách: +84 847 577 799

## r0338 · `ac-seed-000829` · test_ood

- `r0338-01` **label**: Astra NATIONAL_ID+TAX_CODE `031 325 345 919` (complete, person, disclosed); stored NATIONAL_ID `031 325 345 919` (complete, person, disclosed)
  > … "filing_type": "dependent_deduction", ⏎     "relation_code": "CHILD", ⏎     "f3": "⟪«031 325 345 919»⟫", ⏎ } ⏎  ⏎ dispatch_registration(entry, filing_date, effective_date)

## r0390 · `ac-fill-test-000132` · test

- `r0390-01` **label** — stored as a label outside Layer 1: Astra OLD_NATIONAL_ID `337 633 065` (complete, person, disclosed); stored OTHER_ID `337 633 065` (complete, person, disclosed)
  > …i pham vi", ⏎   "c1": "Pham Thi My", ⏎   "c2": "myxinh800/113.71.241.240", ⏎   "c3": "⟪«337 633 065»⟫/9495 4671 2225", ⏎   "ghi_chu": "Kiểm toán nội bộ xuất danh sách truy cập số dư t…

## r0395 · `ac-fill-test-000361` · test

- `r0395-01` **attribute**: Astra NATIONAL_ID+TAX_CODE `079 077 670 756` (complete, person, not disclosed); stored NATIONAL_ID+TAX_CODE `079 077 670 756` (complete, person, disclosed)
  > …ma goi st220n ⏎ [2026-05-14 09:12:04] them: ho va ten nguyen hong tin, ma so thue ⟪«079 077 670 756»⟫ ⏎ [2026-05-14 09:12:05] them: ho va ten nguyen thanh vy, so dinh danh ca nhan 040…
- `r0395-02` **attribute**: Astra NATIONAL_ID `040 096 336 049` (complete, person, not disclosed); stored NATIONAL_ID `040 096 336 049` (complete, person, disclosed)
  > …756 ⏎ [2026-05-14 09:12:05] them: ho va ten nguyen thanh vy, so dinh danh ca nhan ⟪«040 096 336 049»⟫, ma so thue 8976 595 643
- `r0395-03` **attribute**: Astra TAX_CODE `8976 595 643` (complete, person, not disclosed); stored TAX_CODE `8976 595 643` (complete, person, disclosed)
  > …em: ho va ten nguyen thanh vy, so dinh danh ca nhan 040 096 336 049, ma so thue ⟪«8976 595 643»⟫

## r0511 · `ac-fill-test-000286` · test

- `r0511-01` **label**: Astra BANK_ACCOUNT `8909.749.263` (complete, person, disclosed); stored TAX_CODE `8909.749.263` (complete, person, disclosed)
  > … Tài, ⏎ Em gửi lại file hợp đồng, anh check giúp dòng bên cho thuê: Trần Văn Tài, ⟪«8909.749.263»⟫. Phần em anh mới ghi đuôi 3869, em đã bổ sung đủ. Phí quản lý 833k em chuyển và…

## r0640 · `ac-topup-test-000015` · test

- `r0640-01` **attribute**: Astra TAX_CODE `8449 089 671` (complete, person, not disclosed); stored TAX_CODE `8449 089 671` (complete, person, disclosed)
  > …n mềm quản lý thân chủ", ⏎   "than_chu": [ ⏎     {"ho_ten": "vũ thị tuyết", "mst": "⟪«8449 089 671»⟫", "email": "tuyetvu63@outlook.com"}, ⏎     {"ho_ten": "thach minh giang", "mst": …
- `r0640-02` **attribute**: Astra EMAIL `tuyetvu63@outlook.com` (complete, person, not disclosed); stored EMAIL `tuyetvu63@outlook.com` (complete, person, disclosed)
  > …  "than_chu": [ ⏎     {"ho_ten": "vũ thị tuyết", "mst": "8449 089 671", "email": "⟪«tuyetvu63@outlook.com»⟫"}, ⏎     {"ho_ten": "thach minh giang", "mst": "8120 289 003", "email": null} ⏎   ]…
- `r0640-03` **attribute**: Astra TAX_CODE `8120 289 003` (complete, person, not disclosed); stored TAX_CODE `8120 289 003` (complete, person, disclosed)
  > …, "email": "tuyetvu63@outlook.com"}, ⏎     {"ho_ten": "thach minh giang", "mst": "⟪«8120 289 003»⟫", "email": null} ⏎   ] ⏎ }

## r0667 · `ac-fill-test-000064` · test

- `r0667-01` **attribute**: Astra NATIONAL_ID+TAX_CODE `014 307 853 307` (complete, person, not disclosed); stored NATIONAL_ID+TAX_CODE `014 307 853 307` (complete, person, disclosed)
  > …điện thoại,Email,Mã số thuế,Ghi chú ⏎ HS-2026-01,<Họ và tên>,09xxxxxxxx,{{email}},⟪«014 307 853 307»⟫,Dữ liệu seed import hồ sơ văn phòng luật ⏎ HS-2026-02,<Ho va ten>,[So dien thoai]…

## r0692 · `ac-fill-test-000341` · test

- `r0692-01` **label**: Astra OLD_NATIONAL_ID `631 627 998` (complete, person, disclosed); stored BANK_ACCOUNT `631 627 998` (complete, person, disclosed)
  > …Đại học Tôn Đức Thắng ⏎ Thông tin đối chiếu Bên B: ⏎ - Mục 1: 8473 298 845 ⏎ - Mục 2: ⟪«631 627 998»⟫ ⏎ - Mục 3: GV72491 ⏎  ⏎ Điều 1. Nội dung hợp tác ⏎ Bên B đảm nhận giảng dạy học phần ki…

## r0701 · `ac-topup-testood-000010` · test_ood

- `r0701-01` **attribute**: Astra IP_ADDRESS `113.26.163.187` (complete, person, not disclosed); stored IP_ADDRESS `113.26.163.187` (complete, person, disclosed)
  > …liệu kiểm thử: khóa tài khoản sinh viên sau ba lần đăng nhập sai ⏎ "địa chỉ IP": "⟪«113.26.163.187»⟫" ⏎ "mật khẩu đã nhập": "Sontra!44" ⏎ "số lần sai": 3 ⏎ "mã hóa đơn học phí": "HD20260…

## r0749 · `ac-fill-testood-000002` · test_ood

- `r0749-01` **label**: Astra NATIONAL_ID `791165677810` (complete, person, disclosed); stored DRIVER_LICENSE `791165677810` (complete, person, disclosed)
  > …anh pho ho chi minh. ⏎  ⏎ thong tin ban tuong trinh mot: ⏎ muc 1: tran mai chi ⏎ muc 2: ⟪«791165677810»⟫/53-v3 725.63 ⏎ muc 3: tranmchi25@gmail.com ⏎ noi dung: di chuyen dung lan duong, ph…
- `r0749-02` **label**: Astra NATIONAL_ID `790090012345` (complete, person, not disclosed); stored DRIVER_LICENSE `790090012345` (complete, person, not disclosed)
  > …lan khi vuot. ⏎  ⏎ de nghi ket qua tom tat hien thi chuoi doi soat theo gia tri mau ⟪«790090012345»⟫ (tuong ung muc 2). tran trong cam on.

## r0767 · `ac-seed-000813` · test_ood

- `r0767-01` **kind** — stored as a look-alike: Astra SECRET:card_expiry `08/2029`; stored NEG:non_dob_date `08/2029`
  > …edit Card) ⏎ Issuing Bank: MSB ⏎ Card Number: 2543 9948 7984 9853 ⏎ Card Expiry Date: ⟪«08/2029»⟫ ⏎ Billing Currency: VND ⏎  ⏎ SECTION 4: EMPLOYER AND CORPORATE BENEFIT REFERENCE ⏎ Note…

## r0796 · `ac-topup-test-000008` · test

- `r0796-01` **attribute**: Astra TAX_CODE `8943 425 935` (complete, person, not disclosed); stored TAX_CODE `8943 425 935` (complete, person, disclosed)
  > 2026-11-03 09:14:07 info seed_than_chu: thêm thân chủ "vũ văn dũng" mst="⟪«8943 425 935»⟫" cccd=*** sđt=09xxxxxxxx ip=113.4.190.22 ⏎ 2026-11-03 09:14:08 warn seed_than_chu…
- `r0796-02` **attribute**: Astra IP_ADDRESS `113.4.190.22` (complete, person, not disclosed); stored IP_ADDRESS `113.4.190.22` (complete, person, disclosed)
  > …_chu: thêm thân chủ "vũ văn dũng" mst="8943 425 935" cccd=*** sđt=09xxxxxxxx ip=⟪«113.4.190.22»⟫ ⏎ 2026-11-03 09:14:08 warn seed_than_chu: bỏ qua thân chủ "nguyễn thị xuân" mst="…
- `r0796-03` **attribute**: Astra TAX_CODE `8822 363 755` (complete, person, not disclosed); stored TAX_CODE `8822 363 755` (complete, person, disclosed)
  > … ⏎ 2026-11-03 09:14:08 warn seed_than_chu: bỏ qua thân chủ "nguyễn thị xuân" mst="⟪«8822 363 755»⟫" do thiếu cccd ⏎ 2026-11-03 09:14:08 info seed_than_chu: hoàn tất, đã ghi 1 dòng …

## r0888 · `ac-seed-000320` · test

- `r0888-01` **label**: Astra HEALTH_INSURANCE `5630302292` (complete, person, disclosed); stored SOCIAL_INSURANCE `5630302292` (complete, person, disclosed)
  > …08 / 59649358373111 techcombank ⏎  ⏎ and the little guy: ⏎ trần hữu tú / 13/12/2025 / ⟪«5630302292»⟫ ⏎  ⏎ he arrived by emergency c-section, a bit early, and had mild jaundice so we st…
