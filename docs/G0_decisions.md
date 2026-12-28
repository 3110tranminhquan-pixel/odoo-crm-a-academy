# G0 – Các quyết định cần chốt trước khi code và train

**Người chủ trì:** Trần Minh Quân (Leader) · **Hạn chốt:** Chủ nhật 27/12/2026 (cuối Tuần 2) · **Đã chốt mục 1–3:** 21/12/2026, sau khi xem phân tích Tuần 1 của các luồng · **Rà lại:** 23/12/2026, không đổi quyết định nào; cập nhật số liệu G0-A5, G0-A8

Đề bài ghi rõ: chính sách nào tài liệu chưa có căn cứ thì **phải chốt ở G0**, không được tự đặt rồi hard-code. File này liệt kê từng điểm, đề xuất mặc định của nhóm và trạng thái.

**Cách dùng:**
1. Người phụ trách luồng đọc mục của luồng mình ở Tuần 1, góp ý trong group nếu muốn đổi.
2. Tuần 2 Leader chốt, đổi trạng thái thành ✅ và ghi ngày.
3. Giá trị nào là tham số thì phải đọc từ `ir.config_parameter` hoặc dữ liệu cấu hình, **không viết cứng trong code**.

| Trạng thái | Nghĩa |
|---|---|
| 🟨 Đề xuất | Nhóm đề xuất, chưa chốt |
| ✅ Đã chốt | Leader đã chốt, ghi ngày |
| 🔁 Đổi | Đã chốt nhưng sau đó đổi, ghi lý do |

---

## 1. Nền tảng

| Mã | Điểm cần chốt | Đề xuất | Trạng thái |
|---|---|---|---|
| G0-P1 | Phiên bản | Odoo 19.0 Community (image `odoo:19.0`), PostgreSQL 15 | ✅ 21/12/2026 |
| G0-P2 | Module phụ thuộc | `crm`, `sale_crm` (kéo theo `sale`). Không dùng app Enterprise | ✅ 21/12/2026 |
| G0-P3 | Model native dùng lại | `crm.lead`, `crm.stage`, `crm.lost.reason`, `crm.team`, `mail.activity`, `mail.activity.type`, `calendar.event`, `sale.order`, `res.partner`, `product.product`, `utm.source` | ✅ 21/12/2026 |
| G0-P4 | XML ID view gốc để kế thừa | Form: `crm.crm_lead_view_form`; list cơ hội: `crm.crm_case_tree_view_oppor`; list lead: `crm.crm_case_tree_view_leads`; tìm kiếm: `crm.view_crm_case_leads_filter`; kanban: `crm.crm_case_kanban_view_leads` (đã đối chiếu source 19.0) | ✅ 21/12/2026 |
| G0-P5 | Số công ty | 1 công ty cho demo; test vẫn có ca 2 công ty theo hướng dẫn | ✅ 21/12/2026 |
| G0-P6 | Tiền tệ, múi giờ, ngôn ngữ | VND, Asia/Ho_Chi_Minh. Ngôn ngữ database **English (US)** để nhãn tiếng Việt của nhóm (giai đoạn, loại hoạt động) không bị bản dịch có sẵn của Odoo ghi đè | ✅ 21/12/2026 |

## 2. Nghiệp vụ theo luồng

| Mã | Luồng | Điểm cần chốt | Đề xuất | Trạng thái |
|---|---|---|---|---|
| G0-B1 | MF-01 | Trường bắt buộc khi tiếp nhận | Tên liên hệ + (email hoặc SĐT) + nguồn + khóa học quan tâm | ✅ 21/12/2026 |
| G0-B2 | MF-01 | Khóa chống trùng khi tiếp nhận | `nguồn + mã nguồn` (`erp_intake_key`), UNIQUE | ✅ 21/12/2026 |
| G0-B3 | MF-01 | Dấu hiệu nghi trùng | Trùng email chuẩn hóa hoặc trùng SĐT chuẩn hóa với lead khác → `need_review`, không tự gộp | ✅ 21/12/2026 |
| G0-B4 | MF-01 | Hạn liên hệ đầu tiên | 24 giờ kể từ khi tạo (tham số `first_contact_hours`) | ✅ 21/12/2026 |
| G0-B5 | MF-01 | Quy tắc phân công | Theo khóa học quan tâm → đội; trong đội xoay vòng (round-robin) | ✅ 21/12/2026 |
| G0-B6 | MF-01 | Consent | Bắt buộc tick "Đồng ý cho liên hệ" mới được tạo hoạt động liên hệ | ✅ 21/12/2026 |
| G0-B7 | MF-02 | Tiêu chí đủ điều kiện (qualification) | Có nhu cầu (`erp_need_note`), ngày muốn học, mức phù hợp ≠ thấp, có email hoặc SĐT | ✅ 21/12/2026 |
| G0-B8 | MF-02 | Khi loại lead | Bắt buộc lý do; gọi "mất" native với lý do "Không phù hợp" | ✅ 21/12/2026 |
| G0-B9 | MF-03 | Danh sách giai đoạn | Mới → Đã tư vấn → Học thử → Báo giá học phí → Chốt đăng ký (thắng); đổi tên 4 giai đoạn native, thêm 1 | ✅ 21/12/2026 |
| G0-B9b | MF-03 | Cách đổi giai đoạn | Tắt kéo thả trên kanban; đổi giai đoạn qua wizard "Chuyển giai đoạn" (phát hiện xung đột bằng `erp_version`) hoặc nút Thắng/Mất native | ✅ 21/12/2026 |
| G0-B10 | MF-03 | Điều kiện vào giai đoạn | Học thử: có `erp_trial_date`; Báo giá học phí: có doanh thu dự kiến > 0; Chốt đăng ký: có `erp_won_evidence` | ✅ 21/12/2026 |
| G0-B11 | MF-03 | Lý do mất | Học phí cao; Chọn trung tâm khác; Lịch học không phù hợp; Không liên lạc được; Chưa có nhu cầu; Không phù hợp | ✅ 21/12/2026 |
| G0-B12 | MF-03 | Chính sách mở lại | Ai có quyền sửa cơ hội đều mở lại được, bắt buộc lý do, giữ lịch sử cũ | ✅ 21/12/2026 |
| G0-B13 | MF-04 | Loại hoạt động bắt buộc ghi kết quả | Gọi tư vấn, Hẹn học thử | ✅ 21/12/2026 |
| G0-B14 | MF-04 | Quy tắc nhắc quá hạn | Lead quá hạn liên hệ đầu tiên mà chưa có hoạt động nào **hoàn thành** → mỗi ngày tối đa 1 nhắc (sửa 27/12: trước đó là "chưa có hoạt động nào", không nhắc được vì MF-01 luôn tạo sẵn hoạt động) | ✅ 27/12/2026 |
| G0-B15 | MF-04 | Ghi chú riêng | Chỉ thành viên cùng đội (`team_id`) và Quản lý đọc được | ✅ 21/12/2026 |
| G0-B16 | MF-05 | Điều kiện bàn giao | Có khách (`partner_id`), có khóa học (`erp_course_product_id`) **đang bán** (`sale_ok = True`, đề xuất của Phúc ở Tuần 1), doanh thu dự kiến > 0 | ✅ 21/12/2026 |
| G0-B17 | MF-05 | Quyền gộp | Nhân viên gộp được lead của mình; nếu ≥ 2 hồ sơ có báo giá chưa hủy thì chỉ Quản lý | ✅ 21/12/2026 |
| G0-B18 | MF-05 | Gộp khách hàng (`res.partner`) | Dùng wizard native "Merge Contacts", chỉ Quản lý | ✅ 21/12/2026 |

## 3. AI

| Mã | Điểm cần chốt | Đề xuất | Trạng thái |
|---|---|---|---|
| G0-A1 | Dữ liệu AI-01 | X Education Leads (9.240 dòng, 37 cột). Nguồn: Kaggle `amolbhone/lead-score-case-study` (giấy phép trang ghi CC0, dữ liệu gốc từ case study UpGrad), tải 17/12/2026. Nguồn tải, giấy phép, checksum ở `docs/ai/data_manifest_ai01.md`. Không commit file CSV | ✅ 21/12/2026 |
| G0-A2 | Thiếu cột thời gian (AI-01) | Dùng `Lead Number` làm thứ tự thời gian (giả định số tăng dần theo thời điểm tạo). Kiểm tra giả định bằng biểu đồ tỷ lệ chuyển đổi theo `Lead Number`. Nếu giả định không đứng vững thì chuyển sang chia phân tầng và ghi rõ là sai lệch so với đề. **Kết quả kiểm tra 17/12:** tỷ lệ chuyển đổi theo 10 khoảng dao động 32,7%–45,8% (dữ liệu trôi theo thời gian; train 37,9%, val 44,6%, test 35,3%). Giữ cách chia theo `Lead Number` (đúng tinh thần đánh giá theo thời gian), ghi drift vào model card; calibration học bằng cross-validation trong phần dữ liệu train (không học riêng trên val); báo ECE theo từng fold | ✅ 21/12/2026 |
| G0-A3 | Cột bị loại (AI-01) | **Loại vì rò rỉ nhãn** (do nhân viên điền hoặc ghi nhận sau khi chăm sóc): `Tags`, `Last Activity`, `Last Notable Activity`, `Lead Quality`, `Lead Profile`, `Asymmetrique Activity Index`, `Asymmetrique Profile Index`, `Asymmetrique Activity Score`, `Asymmetrique Profile Score`. **Loại vì không dùng hoặc thiếu nhiều:** `Prospect ID` (mã định danh), `Country`, `City` (không ánh xạ được sang bối cảnh Việt Nam), `How did you hear about X Education` (thiếu 80% trên train). `Lead Number` giữ lại **chỉ để sắp thứ tự và chia tập**, không làm feature | ✅ 21/12/2026 |
| G0-A4 | Tỷ lệ chia (AI-01) | 70/15/15 theo thứ tự `Lead Number`; 3 rolling-origin folds trên 85% đầu; test cuối chỉ mở 1 lần | ✅ 21/12/2026 |
| G0-A5 | Tiêu chí thắng baseline (AI-01) | Chính: Macro-F1 cao hơn baseline mạnh nhất ≥ 5 điểm %. **Tiêu chí thay thế (khai báo trước train):** nếu baseline mạnh nhất đã đạt Macro-F1 validation ≥ 0,85 (gần trần) thì đạt khi Macro-F1 không thấp hơn quá 1 điểm % **và** ECE giảm ≥ 20% tương đối **và** PR-AUC ≥ baseline. **Kết quả 23/12:** baseline mạnh nhất (Logistic, C = 0,1) đạt Macro-F1 validation 0,811 < 0,85 → áp dụng tiêu chí chính, model đề xuất cần ≥ 0,861 | ✅ 21/12/2026 (cập nhật số liệu 23/12) |
| G0-A6 | Dữ liệu AI-02 | Febrl (`recordlinkage.datasets`, `recordlinkage` 0.16, BSD-3-Clause) làm benchmark có nhãn; dữ liệu tên Việt do script sinh ra chỉ dùng train bổ sung + stress test + demo | ✅ 21/12/2026 |
| G0-A7 | Ánh xạ trường AI-02 | Febrl: `given_name`, `surname`, `address_1`, `suburb`, `postcode`, `state`, `date_of_birth`. **Không dùng `soc_sec_id`** vì lead Odoo không có trường tương đương (áp dụng cho mọi model để công bằng). Odoo: `contact_name` (tách họ/tên), `email_normalized`, `phone_sanitized`, `street`, `city`. Baseline 1 "khớp chính xác email/SĐT" trên Febrl suy biến thành thứ tự blocking (Febrl không có email/SĐT) – ghi rõ trong báo cáo | ✅ 21/12/2026 |
| G0-A8 | Định nghĩa context/candidate (AI-02) | Context = 1 hồ sơ truy vấn; candidate = top-50 hồ sơ từ blocking; nhãn = cùng thực thể gốc trong Febrl. Blocking = hợp candidate theo **họ tên** (TF-IDF ký tự 3-gram) và theo **khóa phụ postcode/năm sinh**, giữ top-50 (theo protocol mục 2.3). Khóa phụ đã bổ sung 23/12 (cùng postcode hoặc cùng ngày sinh): blocking recall train 99,48%, val 99,87%, test 100% (bản Tuần 1 chỉ dùng họ tên: 94,99% / 97,77% / 98,14%) | ✅ 21/12/2026 (cập nhật số liệu 23/12) |
| G0-A9 | Chia dữ liệu (AI-02) | Theo thực thể gốc (`rec-<id>`), 70/15/15; ≥ 100 context test; ≥ 30% negative là hard negative (lấy từ blocking) | ✅ 21/12/2026 |
| G0-A10 | Ngưỡng abstain | AI-01: độ tin cậy < 0,6 hoặc thiếu > 30% feature → abstain. AI-02: điểm top-1 < ngưỡng chọn trên validation → "không có trùng" | ✅ 21/12/2026 |
| G0-A11 | Phần cứng | Laptop cá nhân, CPU; model scikit-learn nên train dưới 10 phút | ✅ 21/12/2026 |
| G0-A13 | Tiêu chí thắng baseline (AI-02) | Chính: NDCG@5 cao hơn baseline mạnh nhất ≥ 5 điểm % (chạy thử sơ bộ 17/12 trên validation: baseline Jaro-Winkler 0,926; model đề xuất 1,000). **Dự phòng (khai báo trước):** nếu baseline mạnh nhất đạt NDCG@5 validation ≥ 0,95 thì đạt khi NDCG@5/Recall@5 không thấp hơn quá 1 điểm % **và** F1 nhận diện "không có trùng" cao hơn ≥ 5 điểm % | ✅ 21/12/2026 |
| G0-A12 | Giới hạn công bố | Febrl là dữ liệu tiếng Anh; dữ liệu tên Việt là giả lập; chưa có dữ liệu khách hàng thật vì lý do bảo mật | ✅ 21/12/2026 |

## 4. Quy trình nhóm

| Mã | Điểm cần chốt | Đề xuất | Trạng thái |
|---|---|---|---|
| G0-T1 | Độ dài sprint | 1 tuần, thứ Tư → thứ Ba (thứ Tư là buổi học). Sprint 1: 16/12 → 22/12/2026 | ✅ 17/12/2026 |
| G0-T2 | Hạn nộp hằng tuần | 23:59 Chủ nhật; Leader kiểm tra sáng thứ Hai; báo cáo tuần thứ Ba | ✅ 16/12/2026 |
| G0-T3 | Duyệt trước khi lên GitHub | Gửi group trước, được chốt mới mở Pull Request | ✅ 16/12/2026 |
| G0-T4 | Tiêu chí hoàn thành task | Theo `CONTRIBUTING.md` mục 1.4 (Definition of Done) | ✅ 16/12/2026 |
| G0-T5 | Tuần 8 trùng Tết (Tết Nguyên đán 06/02/2027) | Hạn Sprint 8 dời lên **23:59 thứ Năm 04/02/2027** | 🟨 chờ cả nhóm đồng ý |
