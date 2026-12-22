# Manifest dữ liệu AI-02 (DATA-01)

**Người phụ trách:** Trần Minh Quân

## 1. Benchmark Febrl

| Mục | Giá trị |
|---|---|
| Tên | Febrl dataset 3 |
| Nguồn | Thư viện Python `recordlinkage` (`recordlinkage.datasets.load_febrl3`) – phiên bản **0.16** (`pip show recordlinkage`), lấy ngày 17/12/2026 |
| Giấy phép | BSD-3-Clause (theo package `recordlinkage`; đã đọc file LICENSE trong `recordlinkage-0.16.dist-info`, Copyright (c) 2016-2018 Jonathan de Bruin) |
| Nguồn gốc dữ liệu | Sinh bởi công cụ Febrl (Christen), là benchmark chuẩn cho bài toán so khớp hồ sơ; không phải dữ liệu người thật |
| Số bản ghi | 5.000 (2.000 gốc, 3.000 bản trùng) – đã kiểm tra khi tải |
| Số cặp trùng có nhãn | 6.538 – đã kiểm tra khi tải |
| Trường | `given_name`, `surname`, `street_number`, `address_1`, `address_2`, `suburb`, `postcode`, `state`, `date_of_birth`, `soc_sec_id` (`soc_sec_id` không dùng làm đặc trưng – G0-A7) |
| Thực thể | `entity_id` tách từ `rec_id` |
| Split | 70/15/15 theo `entity_id`, seed 42; val/test giữ 20% thực thể không có bản trùng (no-match). Blocking: TF-IDF ký tự 3-gram trên họ tên đã chuẩn hóa, top-50 láng giềng, chỉ tìm trong cùng tập. Script: `ai/ai02_dedup/prepare_febrl.py`. Số liệu ở bảng 1.1 |
| SHA-256 file split | `42b4f3d78e6e09e461e4c81b2ed7abc667d8e1824029879ceddeaba641d6a49a` (`data/processed/split_ids.json`; chạy lại ra cùng giá trị) |
| Vị trí lưu | `ai/ai02_dedup/data/processed/` (`febrl3_records.csv`, `febrl3_pairs.csv`, `split_ids.json`, `stats.json`) – đã bị `.gitignore` chặn, không commit; tạo lại bằng script |
| Môi trường chạy | Python 3.11.18 · recordlinkage 0.16 · pandas 2.2.3 · numpy 2.1.3 · scikit-learn 1.6.1 |

### 1.1 Số liệu mỗi tập (từ `data/processed/stats.json`, chạy ngày 17/12/2026)

| Tập | Bản ghi | Thực thể | Context | Context có bản trùng | Cặp có nhãn | Cặp dương | % hard negative | Blocking recall |
|---|---|---|---|---|---|---|---|---|
| Train | 3.483 | 1.400 | 3.483 | 2.895 | 174.150 | 8.657 | 95,03% | 94,99% |
| Val | 666 | 300 | 666 | 508 | 33.300 | 1.535 | 95,39% | 97,77% |
| Test | 658 | 300 | 658 | 497 | 32.900 | 1.527 | 95,36% | 98,14% |

Script kết thúc với "Đạt mức sàn DATA-04" (≥ 500 context, ≥ 100 context test, ≥ 5.000 cặp có nhãn, hard negative ≥ 30% mỗi tập).

**Nhận xét:**

- Blocking recall là tỷ lệ cặp trùng thật lọt vào top-50 candidate. Khoảng 2–5% cặp trùng bị mất ngay ở bước blocking, nên Recall@5 tối đa có thể đạt trên test khoảng 0,98. Vẫn cao hơn nhiều so với ngưỡng Recall@5 ≥ 0,80.
- Blocking hiện chỉ dùng họ tên. Protocol mục 2.3 có nhắc thêm khóa phụ postcode/năm sinh; chưa bổ sung. Đã chốt ở G0-A8 (18/12): bổ sung khóa phụ ở Tuần 2, cập nhật lại bảng 1.1.
- Hard negative ~95% cho thấy hầu hết candidate là hồ sơ giống tên nhưng khác người, đúng tính chất bài toán khó.

## 2. Dữ liệu tên Việt giả lập

| Mục | Giá trị |
|---|---|
| Script | `ai/ai02_dedup/gen_vn_synthetic.py` (seed 2026) |
| Vai trò | Chỉ train bổ sung + stress test; **không** dùng tính metric chính |
| Loại biến đổi | Bỏ dấu, viết hoa/thường, đảo họ-tên, gõ sai 1 ký tự, đổi SĐT, email dùng chung trong gia đình, hai người trùng tên khác người, công ty con |
| Số thực thể / bản ghi | (Tuần 2 điền sau khi chạy script) |

## 3. Bộ ca khó viết tay

| Mục | Giá trị |
|---|---|
| File | `ai/ai02_dedup/data/vn_hard_cases.csv` (dữ liệu giả, được commit) |
| Số ca | 40 |
| Người viết | Trần Minh Quân (viết tay, không dùng script) |
| Vai trò | Demo + báo cáo riêng ca khó; không gộp vào metric chính |
