# Manifest dữ liệu AI-01 (DATA-01)

**Người phụ trách:** Trần Minh Quân · Điền ở Tuần 1–2, cập nhật khi dữ liệu thay đổi.

| Mục | Giá trị |
|---|---|
| Tên dataset | X Education – Leads.csv |
| Nguồn / URL tải | https://www.kaggle.com/datasets/amolbhone/lead-score-case-study (bộ "Lead Score - Upgrad Case study about X Education", Version 3). Chỉ tải 2 file `Leads.csv` và `Leads Data Dictionary.xlsx` |
| Chủ sở hữu / người đăng | Người đăng trên Kaggle: AMOL BHONE (cập nhật 16/09/2022). Dữ liệu gốc từ case study Lead Scoring của UpGrad (công ty giả định X Education) |
| Giấy phép | Trang Kaggle ghi **CC0: Public Domain**. Vì dữ liệu gốc thuộc case study UpGrad và người đăng lại tự gắn nhãn CC0, nhóm chỉ dùng cho mục đích học tập, **không phân phối lại** dữ liệu (không đưa lên GitHub) |
| Ngày tải | 17/12/2026 |
| Đơn vị mẫu | 1 lead |
| Số dòng × cột gốc | 9.240 × 37 (đã kiểm tra khi tải, tên cột khớp mô tả trong protocol) |
| SHA-256 file gốc | `1426dffd94246b8c7f08d1080d9c04115a0c4b67eadcba1ed9d2fa10d3762802` (2.368.803 byte; Kaggle trả về dạng zip, đã giải nén ra `Leads.csv`) |
| Vị trí lưu | `ai/ai01_lead_scoring/data/raw/Leads.csv` (đã bị `.gitignore` chặn, **không commit**) |
| Target | `Converted` |
| Tỷ lệ nhãn | 0: 5.679 · 1: 3.561 (38,54% chuyển đổi) |
| Thời gian thu thập | Không có cột thời gian → dùng `Lead Number` làm thứ tự (G0-A2) |
| Cột bị loại | Xem `experiment_protocol.md` mục 1.2. Đã loại 13 cột: Tags, Last Activity, Last Notable Activity, Lead Quality, Lead Profile, 4 cột Asymmetrique (rò rỉ nhãn hoặc do nhân viên điền sau khi chăm sóc); Prospect ID (mã định danh); Country, City (không dùng); How did you hear about X Education (thiếu 80%) |
| Số dòng sau làm sạch | 9.240 |
| Dòng bị loại và lý do | 0 dòng. Giá trị `Select` được coi là thiếu; thiếu được giữ làm một mức riêng, không xóa dòng |
| Split | Train / Val / Test theo `Lead Number` (70/15/15): train 6.468 dòng (2.454 dương, 37,9%) · val 1.386 (618 dương, 44,6%) · test 1.386 (489 dương, 35,3%). Kèm 3 rolling fold. SHA-256 của `split_ids.json`: `8a0474738a078deb14fea5a9e5e2f629f3b996924dde8857499e7d4d579db5d6` (chạy lại `prepare.py` ra cùng giá trị) |
| PII | Không có tên/email/SĐT thật trong dataset |
| Ánh xạ sang Odoo | `experiment_protocol.md` mục 1.3 |
| Môi trường chạy | Python 3.11.18 · pandas 2.2.3 · numpy 2.1.3 · scikit-learn 1.6.1 · matplotlib 3.9.2 (theo `ai/requirements.txt`) |
| EDA (chỉ dùng tập train, trừ hình 1) | `ai/ai01_lead_scoring/eda.py` → 3 hình bên dưới |

## Nhận xét EDA

**Hình 1. Tỷ lệ chuyển đổi theo 10 khoảng `Lead Number`** (dùng toàn bộ nhãn, chỉ để kiểm tra giả định chia theo thời gian):

![Tỷ lệ chuyển đổi theo Lead Number](img/ai01_conversion_by_lead_number.png)

Tỷ lệ dao động 32,7% – 45,8% (chênh 13,1 điểm %): 4 khoảng đầu 34–37%, khoảng 5–8 lên 39–46%, khoảng cuối giảm còn 32,7%. Dữ liệu có trôi theo thời gian, nên tập val (44,6%) và test (35,3%) có tỷ lệ nhãn khác train (37,9%). Đã ghi vào G0-A2 (18/12): giữ chia theo `Lead Number`, calibration học bằng CV trong phần train thay vì trên val, báo ECE theo từng fold và theo lát cắt; ghi drift vào model card.

**Hình 2. Tỷ lệ thiếu theo cột (tập train, tính cả `Select`):**

![Tỷ lệ thiếu theo cột](img/ai01_missing.png)

Các cột thiếu nhiều nhất (How did you hear 80%, Lead Profile 73%, 4 cột Asymmetrique 63,7%, Lead Quality 51%) đều nằm trong danh sách bị loại. Trong các cột được giữ, Specialization thiếu 35,2%, What matters most 29,1%, current occupation 28,8% → giữ "thiếu" làm một mức riêng. Cột số thiếu khoảng 1%.

**Hình 3. Tỷ lệ chuyển đổi theo `Lead Source` (tập train, 10 nguồn nhiều lead nhất):**

![Tỷ lệ chuyển đổi theo Lead Source](img/ai01_target_by_source.png)

Welingak Website (98,9%, n=92) và Reference (89,3%, n=354) gần như luôn chuyển đổi; Google 40,5%, Organic Search 39,6%, Direct Traffic 32,0%, Olark Chat 24,3%. `Lead Source` là feature mạnh. Các nguồn rất ít lead (Click2call 3, bing 5, Press_Release 2) nên gộp thành "Khác" khi train. **Chốt 23/12:** mọi cột phân loại có mức xuất hiện < 10 lần trên train được gộp thành một mức "hiếm" (`min_frequency=10` trong bộ mã hóa của cả 3 model, học trên train). Slice "nguồn hiếm < 50 mẫu" ở protocol mục 1.6 vẫn giữ để báo cáo riêng.

## Kiểm tra rò rỉ (leakage audit) – 23/12/2026

**Cách làm:** script `ai/ai01_lead_scoring/leakage_audit.py`, chỉ dùng **tập train** (6.468 dòng). Với từng cột, huấn luyện cây quyết định chỉ có 1 feature (`max_depth=3`) dự đoán `Converted`, tính ROC-AUC bằng cross-validation 5 fold (cột phân loại mã hóa bằng `TargetEncoder` học trong từng fold). Cột nào AUC > 0,85 thì in cảnh báo "nghi rò rỉ". Kiểm tra cả các cột đã loại ở G0-A3 để có bằng chứng cho việc loại.

| Cột | Nhóm | ROC-AUC (5-fold) | Thiếu trên train | Kết luận |
|---|---|---|---|---|
| `Tags` | Đã loại (G0-A3) | 0,919 | 36,1% | **Rò rỉ** – ghi chú sale điền sau khi gọi (vd "Will revert after reading the email", "Closed by Horizzon"). Vượt ngưỡng 0,85, xác nhận loại đúng |
| `Lead Quality` | Đã loại (G0-A3) | 0,796 | 51,0% | Loại – nhân viên tự đánh giá sau khi chăm sóc; AUC cao dù thiếu 51% |
| `Total Time Spent on Website` | Đang dùng | 0,757 | 0,0% | Giữ – mạnh nhất (0,757) nhưng < 0,85; là hành vi trên web **trước** khi đăng ký |
| `Last Activity` | Đã loại (G0-A3) | 0,744 | 0,9% | Loại – hoạt động **cuối cùng**, ghi nhận sau thời điểm chấm điểm |
| `Last Notable Activity` | Đã loại (G0-A3) | 0,715 | 0,0% | Loại – như Last Activity |
| `What is your current occupation` | Đang dùng | 0,684 | 28,8% | Giữ – có trước thời điểm chấm điểm |
| `Lead Profile` | Đã loại (G0-A3) | 0,662 | 73,0% | Loại – nhân viên phân loại sau tư vấn, thiếu 73% |
| `Lead Source` | Đang dùng | 0,642 | 0,4% | Giữ – có trước thời điểm chấm điểm |
| `missing_ratio` | Đang dùng | 0,639 | 0,0% | Giữ – có trước thời điểm chấm điểm |
| `What matters most to you in choosing a course` | Đang dùng | 0,629 | 29,1% | Giữ – có trước thời điểm chấm điểm |
| `Lead Origin` | Đang dùng | 0,606 | 0,0% | Giữ – có trước thời điểm chấm điểm |
| `Asymmetrique Activity Score` | Đã loại (G0-A3) | 0,596 | 63,7% | Loại – chỉ số do sale chấm sau tương tác, thiếu 63,7% |
| `Specialization` | Đang dùng | 0,577 | 35,2% | Giữ – có trước thời điểm chấm điểm |
| `TotalVisits` | Đang dùng | 0,571 | 1,1% | Giữ – có trước thời điểm chấm điểm |
| `Asymmetrique Profile Index` | Đã loại (G0-A3) | 0,553 | 63,7% | Loại – như trên |
| `Asymmetrique Activity Index` | Đã loại (G0-A3) | 0,552 | 63,7% | Loại – như trên |
| `Asymmetrique Profile Score` | Đã loại (G0-A3) | 0,551 | 63,7% | Loại – như trên |
| `Do Not Email` | Đang dùng | 0,546 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `City` | Đã loại (G0-A3) | 0,538 | 38,6% | Loại – không ánh xạ sang Việt Nam (không phải rò rỉ) |
| `Page Views Per Visit` | Đang dùng | 0,537 | 1,1% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `Lead Number` | Chỉ sắp xếp | 0,530 | 0,0% | Chỉ để sắp thứ tự/chia tập, không làm feature; AUC ≈ 0,5 nên không mang thông tin nhãn |
| `How did you hear about X Education` | Đã loại (G0-A3) | 0,523 | 80,0% | Loại – thiếu 80% |
| `A free copy of Mastering The Interview` | Đang dùng | 0,520 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `Country` | Đã loại (G0-A3) | 0,519 | 27,3% | Loại – không ánh xạ sang Việt Nam (không phải rò rỉ) |
| `Through Recommendations` | Đang dùng | 0,501 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `Newspaper Article` | Đang dùng | 0,500 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `Do Not Call` | Đang dùng | 0,500 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `X Education Forums` | Đang dùng | 0,500 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `Newspaper` | Đang dùng | 0,500 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `Digital Advertisement` | Đang dùng | 0,500 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |
| `Search` | Đang dùng | 0,499 | 0,0% | Giữ – gần như không phân biệt được một mình (AUC ≈ 0,5) |

**Kết luận:**

- Không có cột **đang dùng** nào vượt ngưỡng 0,85. Cột mạnh nhất là `Total Time Spent on Website` (0,757), là hành vi trên website trước khi đăng ký nên hợp lệ.
- Cột duy nhất vượt ngưỡng là `Tags` (0,919), đã loại từ G0-A3. Nhìn giá trị cụ thể: "Will revert after reading the email" có 97% chuyển đổi, "Closed by Horizzon" 99%, "Lost to EINS" 98%, còn "Ringing", "switched off" chỉ 2–3%. Đây là ghi chú sale điền **sau** khi gọi, tức là đã biết kết quả → rò rỉ rõ ràng.
- `Lead Quality` (0,796), `Last Activity` (0,744), `Last Notable Activity` (0,715) chưa vượt 0,85 nhưng vẫn loại vì về nghĩa là thông tin ghi nhận sau thời điểm chấm điểm (đúng lý do ở G0-A3), không phải vì con số.
- `Lead Number` có AUC 0,530 ≈ ngẫu nhiên → dùng để sắp thứ tự không mang thông tin nhãn vào model.

## Baseline trên validation – 23/12/2026

Script `ai/ai01_lead_scoring/train_eval.py`. Chỉ chạy 2 baseline, **chưa** train model đề xuất (theo protocol: chốt tiêu chí so sánh trước, train model đề xuất ở Tuần 3). Ngưỡng phân lớp chọn trên validation (lưới 0,20–0,80 bước 0,01), CI 95% bootstrap 1.000 lần. Số liệu lấy từ `runs/results_folds.json`, `runs/results_val.json` (thư mục `runs/` không commit, chạy lại ra cùng kết quả).

**3 rolling-origin fold** (`--stage val --folds`, mỗi fold đánh giá 924 dòng):

| Model | Fold 1 (train 0–55% → 55–65%) | Fold 2 (0–65% → 65–75%) | Fold 3 (0–75% → 75–85%) | Macro-F1 TB ± độ lệch | ECE TB |
|---|---|---|---|---|---|
| B1 Naive Bayes | 0,758 | 0,804 | 0,793 | 0,785 ± 0,020 | 0,067 |
| B2 Logistic (C = 0,1) | 0,803 | 0,817 | 0,806 | **0,809 ± 0,006** | 0,064 |

Tuning Logistic theo trung bình 3 fold: C = 0,1 → 0,8089; C = 1 → 0,8056; C = 10 → 0,8049. **Chọn C = 0,1.**

**Validation chính** (train 0–70%, đánh giá val 70–85%, 1.386 dòng, 44,6% dương):

| Model | Macro-F1 | CI 95% | Recall lớp 0 | Recall lớp 1 | PR-AUC | ROC-AUC | Brier | ECE | Ngưỡng |
|---|---|---|---|---|---|---|---|---|---|
| B1 Naive Bayes | 0,799 | 0,777 – 0,820 | 0,815 | 0,783 | 0,857 | 0,868 | 0,146 | 0,051 | 0,41 |
| B2 Logistic (C = 0,1) | **0,811** | 0,788 – 0,831 | 0,876 | 0,739 | 0,865 | 0,883 | 0,138 | 0,047 | 0,48 |

**Quyết định tiêu chí (G0-A5):** baseline mạnh nhất là Logistic với Macro-F1 validation 0,811 < 0,85 → **không** kích hoạt tiêu chí thay thế. Model đề xuất ở Tuần 3 phải đạt Macro-F1 validation ≥ **0,861** (cao hơn 0,811 ít nhất 5 điểm %), đồng thời vẫn đạt mức sàn Macro-F1 ≥ 0,75, recall mỗi lớp ≥ 0,60, ECE ≤ 0,10. Đã ghi vào nhật ký protocol mục 5 trước khi train model đề xuất.

Nhận xét: hai baseline đều đã vượt mức sàn 0,75 và ECE đã khá thấp (< 0,07), nên mục tiêu +5 điểm % là khó. Fold 1 thấp hơn hẳn (B1 0,758) vì ít dữ liệu train và tỷ lệ dương khác (38,9% so với 43,6%), phù hợp với hiện tượng trôi dữ liệu đã thấy ở hình 1.

