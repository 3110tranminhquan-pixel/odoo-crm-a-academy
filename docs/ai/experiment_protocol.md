# Protocol thực nghiệm AI (EXP-01) – khóa trước khi train

**Người phụ trách:** Trần Minh Quân · **Người review:** cả nhóm (đọc và góp ý trong group) · **Phiên bản:** 1.0 (KHÓA 23/12/2026) · **Bản nháp đầu:** 0.1 ngày 17/12/2026
**Khóa protocol:** 23/12/2026, sau khi chốt G0 và chạy baseline trên validation. Từ đây mọi thay đổi phải ghi ở mục 5 kèm lý do và **trước** khi mở tập test.

---

## 1. AI-01 – Chấm xác suất chuyển đổi lead (CRM-FR-06)

### 1.1 Câu hỏi nghiệp vụ

Với một lead mới, xác suất người đó đăng ký khóa học là bao nhiêu, để tư vấn viên ưu tiên gọi lead nào trước? Điểm chỉ dùng để **ưu tiên chăm sóc**, không dùng để tự loại hay tự đóng lead.

### 1.2 Dữ liệu

| Mục | Nội dung |
|---|---|
| Nguồn | X Education "Leads.csv" (Kaggle), 9.240 dòng × 37 cột – chi tiết `data_manifest_ai01.md` |
| Đơn vị mẫu | 1 lead |
| Target | `Converted` (1 = đăng ký, 0 = không) |
| Cutoff | Thời điểm chấm điểm; chỉ dùng thông tin có trước kết quả |
| Cột bị loại (rò rỉ / không dùng được) | `Tags`, `Last Activity`, `Last Notable Activity`, `Lead Quality`, `Lead Profile`, `Asymmetrique Activity Index`, `Asymmetrique Profile Index`, `Asymmetrique Activity Score`, `Asymmetrique Profile Score`, `Prospect ID`, `Lead Number` (chỉ dùng để sắp thứ tự), `Country`, `City` (không ánh xạ được sang bối cảnh Việt Nam), `How did you hear about X Education` (thiếu 80%) – phân nhóm theo G0-A3 |
| Giá trị "Select" | Coi là thiếu (missing) |

### 1.3 Feature và ánh xạ sang Odoo

| Feature dataset | Ý nghĩa | Field Odoo khi suy luận |
|---|---|---|
| `Lead Origin` | Kênh tạo lead (form, import, API...) | `erp_ai_lead_origin` (Selection, Quân thêm) |
| `Lead Source` | Nguồn (Google, Direct, Facebook, Reference...) | `source_id.name` ánh xạ qua bảng map |
| `Do Not Email`, `Do Not Call` | Từ chối liên hệ | `erp_ai_do_not_email`, `erp_ai_do_not_call` |
| `TotalVisits` | Số lần vào website | `erp_web_visits` |
| `Total Time Spent on Website` | Tổng thời gian (giây) | `erp_web_time_seconds` |
| `Page Views Per Visit` | Số trang mỗi lượt | `erp_web_pages_per_visit` |
| `What is your current occupation` | Nghề nghiệp | `erp_ai_occupation` |
| `What matters most to you in choosing a course` | Nhu cầu chính | `erp_ai_main_need` |
| `Specialization` | Lĩnh vực quan tâm | `erp_ai_specialization` |
| `A free copy of Mastering The Interview` | Đã nhận tài liệu miễn phí | `erp_ai_free_material` |
| Các cờ quảng cáo (`Search`, `Newspaper Article`, `X Education Forums`, `Newspaper`, `Digital Advertisement`, `Through Recommendations`) | Đã thấy quảng cáo ở kênh | `erp_ai_ad_channels` (Char, danh sách) |
| Đếm số trường thiếu | Độ đầy đủ hồ sơ | tính khi suy luận |

Nhóm feature **tương tác**: `TotalVisits`, `Total Time Spent on Website`, `Page Views Per Visit`.

### 1.4 Chia dữ liệu (DATA-03)

- Sắp xếp theo `Lead Number` tăng dần (giả định G0-A2: số lớn hơn = lead đến sau).
- **Train** 0–70%, **Validation** 70–85% (chọn tham số, ngưỡng), **Test cuối** 85–100% (chỉ mở 1 lần sau khi khóa cấu hình).
- Dữ liệu trôi theo thời gian (kiểm tra 17/12: tỷ lệ chuyển đổi theo 10 khoảng 32,7%–45,8%; train 37,9%, val 44,6%, test 35,3%) → calibration **không** học riêng trên validation mà học bằng cross-validation 5-fold bên trong phần train (`CalibratedClassifierCV(cv=5)`); khi chạy cuối, fit lại trên train + val theo cùng cách.
- **Rolling-origin 3 fold** trên 0–85%: train 0–55% → val 55–65%; train 0–65% → val 65–75%; train 0–75% → val 75–85%. Báo cáo trung bình ± độ lệch.
- Kiểm tra giả định: vẽ tỷ lệ chuyển đổi theo 10 khoảng `Lead Number` và lưu ảnh `docs/ai/img/ai01_conversion_by_lead_number.png`.
- Lưu file ID của từng tập (`split_ids.json`) và SHA-256 vào manifest.
- Imputation, one-hot, scaler chỉ học trên train (dùng `Pipeline` của scikit-learn).
- Mức phân loại xuất hiện < 10 lần trên train gộp thành một mức "hiếm" (`min_frequency=10`), áp dụng cho cả 3 model.
- Kiểm tra rò rỉ trên train trước khi train (`leakage_audit.py`, cây 1 feature, ngưỡng ROC-AUC 0,85) – kết quả ở `data_manifest_ai01.md`.

### 1.5 Mô hình

| Vai trò | Mô hình | Ghi chú |
|---|---|---|
| Baseline 1 (giống Odoo PLS) | Naive Bayes (`CategoricalNB` trên feature rời rạc hóa) | Odoo tự có Predictive Lead Scoring dạng Naive Bayes |
| Baseline 2 | Logistic Regression (one-hot + chuẩn hóa) | Model thống kê chuẩn |
| Đề xuất | `HistGradientBoostingClassifier` + hiệu chỉnh xác suất (isotonic hoặc sigmoid, học bằng CV 5-fold trong phần train – xem 1.4) | Giải thích bằng permutation importance (toàn cục) và đóng góp theo feature cho từng lead |
| Ablation 1 | Đề xuất **bỏ nhóm feature tương tác** | Kiểm tra đóng góp của dữ liệu hành vi |
| Ablation 2 | Đề xuất **bỏ calibration** | Kiểm tra đóng góp của bước hiệu chỉnh vào ECE/Brier |

Không gian tuning (chỉ trên validation): `learning_rate` ∈ {0.05, 0.1}, `max_depth` ∈ {3, 5, None}, `max_iter` ∈ {200, 400}, `l2_regularization` ∈ {0, 1.0}; Logistic `C` ∈ {0.1, 1, 10} chọn theo trung bình macro-F1 của 3 rolling fold (đã chọn C = 0,1 ngày 23/12). Seed: 3 seed {13, 42, 2026} cho model có ngẫu nhiên (HistGradientBoosting); baseline tất định chạy 1 lần.

Ngưỡng phân lớp chọn trên validation (lưới 0,20–0,80). Chạy test cuối: fit lại trên train + val (calibration vẫn CV 5-fold trong phần dữ liệu fit), giữ ngưỡng đã chọn trên validation.

### 1.6 Metric (Classification – chuẩn AI mục 5)

- Chính: **Macro-F1 ≥ 0,75**; recall từng lớp ≥ 0,60.
- Phụ: PR-AUC lớp chuyển đổi, ROC-AUC, Brier, **ECE (10 bin đều) ≤ 0,10** (báo trên test và trên từng rolling fold, vì có drift), coverage khi abstain.
- So baseline: Macro-F1 cao hơn baseline mạnh nhất ≥ 5 điểm %, hoặc tiêu chí thay thế G0-A5 (khai báo trước).
- CI 95%: bootstrap 1.000 lần trên tập test; chênh lệch so baseline dùng paired bootstrap.
- Slice: `Lead Origin`; 5 `Lead Source` nhiều nhất + "khác"; nghề nghiệp; **lead không có lịch sử** (`TotalVisits` = 0 hoặc thiếu); **nguồn hiếm** (< 50 mẫu, đại diện "đổi nguồn chiến dịch"); hồ sơ thiếu ≥ 30% trường.
- Abstain: độ tin cậy `max(p, 1−p)` < 0,6 hoặc thiếu > 30% feature.

### 1.7 Ngân sách

CPU laptop; train mỗi cấu hình < 2 phút; toàn bộ thí nghiệm < 1 giờ. Suy luận 1 lead (kèm giải thích) < 1 giây.

---

## 2. AI-02 – Phát hiện lead/khách trùng (CRM-FR-07)

### 2.1 Câu hỏi nghiệp vụ

Với một lead, trong các hồ sơ người dùng được phép xem, hồ sơ nào nhiều khả năng là **cùng một người** dù thông tin khác nhau (gõ sai, có/không dấu, đổi số điện thoại)? Kết quả chỉ là gợi ý để mở **xem trước gộp** ở MF-05.

### 2.2 Dữ liệu

| Mục | Nội dung |
|---|---|
| Benchmark | Febrl dataset 3 (`recordlinkage.datasets.load_febrl3(return_links=True)`): 5.000 bản ghi (2.000 gốc, 3.000 bản trùng có lỗi), 6.538 cặp trùng có nhãn sẵn; giấy phép BSD-3-Clause – chi tiết `data_manifest_ai02.md` |
| Bổ sung train | Dữ liệu tên Việt giả lập (`ai/ai02_dedup/gen_vn_synthetic.py` + `build_vn_pairs.py`): chia theo nhóm gốc (người + người thân/đồng nghiệp/người trùng tên đi kèm) 85% để **train bổ sung**, 15% làm **stress test**; không dùng để tính metric chính. Lý do bắt buộc: Febrl không có email/SĐT, model chỉ học Febrl sẽ bỏ qua 2 trường này (đã thấy khi chạy thử 17/12) |
| Bộ ca khó tiếng Việt | 40 ca soạn riêng (`ai/ai02_dedup/data/vn_hard_cases.csv`) dùng cho demo và báo cáo riêng |
| Thực thể | Lấy từ `rec_id` dạng `rec-<số>-org` / `rec-<số>-dup-<k>` → `entity_id = <số>` |

### 2.3 Context, candidate và nhãn

- **Context** = 1 hồ sơ truy vấn. **Candidate** = top-50 hồ sơ khác do **blocking** trả về, chỉ tìm trong cùng tập chia. Blocking: lấy hợp của top-100 theo TF-IDF ký tự 3-gram trên họ tên đã chuẩn hóa, các hồ sơ cùng postcode và các hồ sơ cùng ngày sinh; điểm blocking = cosine họ tên + 0,2 nếu cùng postcode + 0,2 nếu cùng năm sinh; giữ 50 điểm cao nhất.
- **Nhãn** = 1 nếu cùng `entity_id`, ngược lại 0. Negative từ blocking là **hard negative** (giống nhau nhưng khác người).
- **No-match**: với 20% thực thể của validation/test, bỏ hết bản trùng khỏi pool để context không có đáp án đúng.

### 2.4 Chia dữ liệu

- Chia theo `entity_id` 70/15/15 (mọi bản ghi của một người nằm cùng một tập). Seed 42.
- Kiểm tra sau chia: ≥ 500 context, ≥ 100 context test, ≥ 2.000 candidate, ≥ 5.000 cặp có nhãn, ≥ 30% negative là hard negative. Ghi số liệu vào manifest.

### 2.5 Đặc trưng cặp

Jaro-Winkler họ, tên; độ giống khi đảo họ/tên; Levenshtein họ tên đầy đủ; Levenshtein địa chỉ; postcode bằng nhau; ngày sinh bằng nhau / cùng năm / đảo ngày-tháng; suburb giống; state bằng nhau; email bằng nhau; SĐT bằng nhau (9 số cuối); số trường thiếu. **Không dùng `soc_sec_id`** (G0-A7). Giá trị thiếu mã hóa −1. Với dữ liệu tiếng Việt và Odoo: chuẩn hóa bỏ dấu, chữ thường, gộp khoảng trắng; email chuẩn hóa; số điện thoại chuẩn hóa (bỏ +84/0 đầu).

### 2.6 Mô hình

| Vai trò | Mô hình |
|---|---|
| Baseline 1 | Khớp chính xác email hoặc SĐT chuẩn hóa xếp trước, còn lại theo thứ tự blocking (trên Febrl không có email/SĐT nên suy biến thành thứ tự blocking – ghi rõ) |
| Baseline 2 | Luật Jaro-Winkler có trọng số cố định (tên 0,4; họ 0,3; địa chỉ 0,2; ngày sinh 0,1), ngưỡng chọn trên validation |
| Đề xuất | Blocking + pair classifier `HistGradientBoostingClassifier` trên đặc trưng 2.5, xếp hạng theo xác suất, ngưỡng abstain τ chọn trên validation |
| Ablation 1 | Đề xuất **bỏ đặc trưng chuẩn hóa tiếng Việt / bỏ dấu và bỏ dữ liệu tiếng Việt bổ sung** (đánh giá trên Febrl và trên stress test tiếng Việt) |
| Ablation 2 | **Bỏ model học**, xếp hạng chỉ theo điểm blocking |

Tuning trên validation như AI-01; 3 seed {13, 42, 2026}.

### 2.7 Metric (Ranking – chuẩn AI mục 5)

- Chính: **NDCG@5 ≥ 0,65**, **Recall@5 ≥ 0,80** trên candidate pool đã chốt.
- Phụ: MRR, precision/recall cho context không có trùng (no-match), Precision@1.
- So baseline mạnh nhất: NDCG@5 cao hơn ≥ 5 điểm % (dự phòng G0-A13 nếu baseline gần trần).
- CI 95%: bootstrap 1.000 lần theo context.
- Slice: bản trùng bị sai họ/tên (lỗi gõ, đảo), thiếu trường, no-match; tên có/không dấu, email dùng chung, trùng tên khác người báo cáo riêng trên stress test tiếng Việt.

---

## 3. Báo cáo bắt buộc (EXP-04)

Cho mỗi chức năng: bảng metric overall + CI; bảng theo slice có số mẫu; confusion matrix (AI-01) / phân bố hạng của đáp án đúng (AI-02); biểu đồ calibration (AI-01); kết quả 3 seed; bảng baseline – đề xuất – 2 ablation trên cùng tập; **≥ 20 lỗi thật** (ID, dự đoán, nhãn đúng, nguyên nhân giả thuyết, cách xử lý) ở `docs/ai/error_analysis_ai0X.md`. Lỗi dùng để cải tiến lấy từ validation, không lấy từ test.

## 4. Vận hành (SYS-04)

- Model registry: `ai/service/models/registry.json` ghi tên, version, ngày train, SHA-256, metric validation.
- Đo p50/p95 thời gian chờ hàng đợi và thời gian suy luận; thử 1 và 5 yêu cầu đồng thời; thử dịch vụ AI tắt/timeout; khởi động lại worker giữa chừng.
- Phát hiện drift cơ bản: so phân bố `Lead Source` và số feature thiếu của 100 yêu cầu gần nhất với tập train, cảnh báo khi lệch > 20%.

## 5. Nhật ký thay đổi protocol

| Ngày | Thay đổi | Lý do | Trước hay sau khi mở test |
|---|---|---|---|
| 23/12/2026 | Khóa protocol, nâng phiên bản 0.1 → 1.0 | Đã chốt G0 (mục 1–3), có số liệu thật để đối chiếu | Trước |
| 23/12/2026 | Blocking AI-02 thêm khóa phụ postcode/ngày sinh (mục 2.3); blocking recall train 94,99% → 99,48%, val 97,77% → 99,87%, test 98,14% → 100% | Đã hẹn ở G0-A8; tên bị sai nhiều thì blocking chỉ theo họ tên bỏ sót cặp trùng | Trước |
| 23/12/2026 | Gộp mức phân loại < 10 lần trên train thành mức "hiếm" (mục 1.4) | Nguồn rất ít lead (Click2call, bing, Press_Release) làm model không ổn định | Trước |
| 23/12/2026 | Calibration khi chạy test cuối: fit lại trên train + val với CV 5-fold, **không** hiệu chỉnh riêng trên val (mục 1.5) | Thống nhất với G0-A2 và mục 1.4 (dữ liệu trôi theo thời gian) | Trước |
| 23/12/2026 | **AI-01 – quyết định tiêu chí G0-A5:** baseline mạnh nhất (Logistic, C = 0,1) đạt Macro-F1 validation 0,811 < 0,85 → dùng **tiêu chí chính**: model đề xuất phải ≥ 0,861 trên validation và hơn baseline ≥ 5 điểm % trên test. Ghi trước khi train model đề xuất | Theo G0-A5, phải khai báo trước khi train | Trước |
| 23/12/2026 | Dữ liệu tên Việt chia theo nhóm gốc thay vì theo từng người; thêm biến đổi "nhập ngược họ/tên" và ca "đồng nghiệp cùng công ty" | Để người thân dùng chung email, người trùng tên, đồng nghiệp nằm cùng tập với bản gốc, tạo đúng hard negative | Trước |
