# Manifest dữ liệu AI-02 (DATA-01)

**Người phụ trách:** Trần Minh Quân

## 1. Benchmark Febrl

| Mục | Giá trị |
|---|---|
| Tên | Febrl dataset 3 |
| Nguồn | Thư viện Python `recordlinkage` (`recordlinkage.datasets.load_febrl3`) – phiên bản (Tuần 2 điền, `pip show recordlinkage`) |
| Giấy phép | BSD-3-Clause (theo package `recordlinkage`) |
| Nguồn gốc dữ liệu | Sinh bởi công cụ Febrl (Christen), là benchmark chuẩn cho bài toán so khớp hồ sơ; không phải dữ liệu người thật |
| Số bản ghi | 5.000 (2.000 gốc, 3.000 bản trùng) |
| Số cặp trùng có nhãn | 6.538 |
| Trường | `given_name`, `surname`, `street_number`, `address_1`, `address_2`, `suburb`, `postcode`, `state`, `date_of_birth`, `soc_sec_id` (`soc_sec_id` không dùng làm đặc trưng – G0-A7) |
| Thực thể | `entity_id` tách từ `rec_id` |
| Split | 70/15/15 theo `entity_id`, seed 42 – số thực thể, số bản ghi, số context, số cặp, % hard negative mỗi tập (Tuần 2 điền) |
| SHA-256 file split | |

## 2. Dữ liệu tên Việt giả lập

| Mục | Giá trị |
|---|---|
| Script | `ai/ai02_dedup/gen_vn_synthetic.py` (seed 2026) |
| Vai trò | Chỉ train bổ sung + stress test; **không** dùng tính metric chính |
| Loại biến đổi | Bỏ dấu, viết hoa/thường, đảo họ-tên, gõ sai 1 ký tự, đổi SĐT, email dùng chung trong gia đình, hai người trùng tên khác người, công ty con |
| Số thực thể / bản ghi | |

## 3. Bộ ca khó viết tay

| Mục | Giá trị |
|---|---|
| File | `ai/ai02_dedup/data/vn_hard_cases.csv` (dữ liệu giả, được commit) |
| Số ca | 40 |
| Người viết | Trần Minh Quân (viết tay, không dùng script) |
| Vai trò | Demo + báo cáo riêng ca khó; không gộp vào metric chính |
