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
| Split | 70/15/15 theo `entity_id`, seed 42; val/test giữ 20% thực thể không có bản trùng (no-match). Blocking (cập nhật 23/12): hợp của top-100 theo TF-IDF ký tự 3-gram trên họ tên đã chuẩn hóa, các hồ sơ cùng postcode và cùng ngày sinh; điểm = cosine họ tên + 0,2 (cùng postcode) + 0,2 (cùng năm sinh); giữ top-50, chỉ tìm trong cùng tập. Script: `ai/ai02_dedup/prepare_febrl.py`. Số liệu ở bảng 1.1 |
| SHA-256 file split | `42b4f3d78e6e09e461e4c81b2ed7abc667d8e1824029879ceddeaba641d6a49a` (`data/processed/split_ids.json`; chạy lại ra cùng giá trị) |
| Vị trí lưu | `ai/ai02_dedup/data/processed/` (`febrl3_records.csv`, `febrl3_pairs.csv`, `split_ids.json`, `stats.json`) – đã bị `.gitignore` chặn, không commit; tạo lại bằng script |
| Môi trường chạy | Python 3.11.18 · recordlinkage 0.16 · pandas 2.2.3 · numpy 2.1.3 · scikit-learn 1.6.1 |

### 1.1 Số liệu mỗi tập (từ `data/processed/stats.json`, chạy lại ngày 23/12/2026 sau khi thêm khóa phụ)

| Tập | Bản ghi | Thực thể | Context | Context có bản trùng | Cặp có nhãn | Cặp dương | % hard negative | Blocking recall |
|---|---|---|---|---|---|---|---|---|
| Train | 3.483 | 1.400 | 3.483 | 2.895 | 174.150 | 9.067 | 94,79% | 99,48% |
| Val | 666 | 300 | 666 | 508 | 33.300 | 1.568 | 95,29% | 99,87% |
| Test | 658 | 300 | 658 | 497 | 32.900 | 1.556 | 95,27% | 100% |

So với bản 17/12 (chỉ blocking theo họ tên): blocking recall train 94,99% → 99,48%, val 97,77% → 99,87%, test 98,14% → 100%. Cách chia theo thực thể không đổi (SHA-256 `split_ids.json` giữ nguyên).

Script kết thúc với "Đạt mức sàn DATA-04" (≥ 500 context, ≥ 100 context test, ≥ 5.000 cặp có nhãn, hard negative ≥ 30% mỗi tập).

**Nhận xét:**

- Blocking recall là tỷ lệ cặp trùng thật lọt vào top-50 candidate. Sau khi thêm khóa phụ, gần như không còn cặp trùng nào bị mất ở bước blocking (≤ 0,5%), nên giới hạn trên của Recall@5 là do model xếp hạng chứ không phải do blocking.
- Các cặp trước đây bị mất là bản trùng sai họ tên nặng (gõ sai nhiều ký tự, đảo họ/tên) nhưng vẫn giữ postcode hoặc ngày sinh – khóa phụ bắt lại được những cặp này.
- Hard negative ~95% cho thấy hầu hết candidate là hồ sơ giống tên nhưng khác người, đúng tính chất bài toán khó.

## 2. Dữ liệu tên Việt giả lập

| Mục | Giá trị |
|---|---|
| Script | `ai/ai02_dedup/gen_vn_synthetic.py` (seed 2026) |
| Vai trò | Chỉ train bổ sung + stress test; **không** dùng tính metric chính |
| Loại biến đổi (bản trùng của **cùng** người) | Bỏ dấu (369), viết hoa/thường (395), gõ sai 1 ký tự (374), nhập ngược họ/tên (334), đổi SĐT (403), đổi định dạng SĐT `+84` (377), bỏ email (386), bỏ địa chỉ (394). Mỗi bản trùng có 1–3 biến đổi ngẫu nhiên |
| Ca khó **khác** người | Người thân dùng chung email (209), trùng họ tên khác người (184), đồng nghiệp cùng công ty – cùng tên miền email (85) |
| Số liệu | 1.500 nhóm gốc · 1.978 người khác nhau · **3.500 bản ghi** (seed 2026, `--entities 1500`) |
| Cách tạo cặp | `ai/ai02_dedup/build_vn_pairs.py`: mỗi bản ghi lấy mọi bản ghi cùng người (dương) + tối đa 20 bản ghi khác người giống tên, chung email, chung SĐT hoặc chung công ty (hard negative). Chia theo nhóm gốc 85/15 (seed 2026) |
| Train bổ sung | 2.966 bản ghi, 1.678 người · 57.960 cặp (3.232 dương) |
| Stress test | 534 bản ghi, 300 người · 9.120 cặp (586 dương) |
| Vị trí lưu | `ai/ai02_dedup/data/processed/` (`vn_synthetic.csv`, `vn_pairs.csv`) – không commit, tạo lại bằng 2 script |

Trong cặp âm của cả hai tập: 53.325 cặp khác người nhưng giống tên, 4.271 cặp có bên là người thân dùng chung email, 3.417 cặp có bên là người trùng tên, 2.249 cặp có bên là đồng nghiệp cùng công ty.

## 3. Bộ ca khó soạn riêng

| Mục | Giá trị |
|---|---|
| File | `ai/ai02_dedup/data/vn_hard_cases.csv` (dữ liệu giả, được commit) |
| Số ca | 40 |
| Cách soạn | Soạn riêng từng ca, có AI hỗ trợ, không lấy từ bộ sinh dữ liệu ở mục 2; Trần Minh Quân phụ trách |
| Vai trò | Demo + báo cáo riêng ca khó; không gộp vào metric chính |
| Cột | `case_id, query_name, query_email, query_phone, cand_name, cand_email, cand_phone, expected, loai_kho, ghi_chu` |
| Phân bổ | 8 có/không dấu (trùng) · 6 email gia đình (không trùng) · 6 đổi SĐT (trùng) · 6 trùng tên khác người (không trùng) · 6 cùng công ty khác người (không trùng) · 8 kết hợp 2–3 khó (5 trùng, 3 không trùng). Tổng: 19 trùng, 21 không trùng |
| Ghi chú | Email dùng tên miền `example.com` / `.example` để chắc chắn không trùng địa chỉ thật |
