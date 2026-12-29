# Kế hoạch quản lý dự án (Project Management Plan)

| Mục | Nội dung |
|---|---|
| Dự án | Phân hệ CRM cho Trung tâm đào tạo A-Academy trên Odoo 19 Community |
| Nhóm | Công nghệ phần mềm – Nhóm A · Trường ĐH Giao thông vận tải TP.HCM |
| Người lập | Trần Minh Quân (Leader) |
| Phiên bản | 1.1 · 29/12/2026 (cuối Sprint 2) |
| Tài liệu liên quan | `docs/SRS.md`, `docs/G0_decisions.md`, `docs/test-plan.md`, `CONTRIBUTING.md`, backlog Jira `CNPMNA` |

**Thành viên**

| Họ tên | Vai trò | Phụ trách chính |
|---|---|---|
| Trần Minh Quân | Leader, quản lý repo, AI | MF-06, MF-07, tích hợp AI, review/merge |
| Mai Hoàng Bảo | Thành viên | MF-01, ma trận phân quyền |
| Phạm Nhật Huy | Thành viên | MF-02, dữ liệu demo dùng chung |
| Nguyễn Tấn Linh | Thành viên | MF-03, báo cáo pipeline |
| Phan Ngọc Gia Ngân | Thành viên | MF-04, kế hoạch và báo cáo kiểm thử |
| Đinh Duy Phúc | Thành viên | MF-05, hướng dẫn triển khai, hướng dẫn sử dụng |

---

## 1. Tổng quan

### 1.1 Phạm vi (Scope)

#### 1.1.1 Tính năng chính

| Mã | Tính năng | Luồng | Mô tả ngắn |
|---|---|---|---|
| FE01 | Tiếp nhận và phân công lead | MF-01 | Nhận đăng ký tư vấn từ nhiều nguồn, bắt buộc consent, chống tạo trùng bằng khóa nguồn, đánh dấu nghi trùng, phân công tư vấn viên xoay vòng theo khóa học, hạn liên hệ đầu tiên 24 giờ |
| FE02 | Đánh giá lead và tạo cơ hội | MF-02 | Kiểm tra tiêu chí đủ điều kiện, chuyển lead thành cơ hội không bị tạo lặp, loại lead bắt buộc lý do |
| FE03 | Pipeline tư vấn | MF-03 | 5 giai đoạn Mới → Đã tư vấn → Học thử → Báo giá học phí → Chốt đăng ký; điều kiện vào giai đoạn; chuyển giai đoạn qua wizard có phát hiện xung đột; thắng/mất có lý do; mở lại giữ lịch sử; báo cáo pipeline |
| FE04 | Hoạt động chăm sóc | MF-04 | Gọi tư vấn, hẹn học thử bắt buộc ghi kết quả; nhắc lead quá hạn mỗi ngày tối đa 1 lần; ghi chú riêng theo đội |
| FE05 | Bàn giao báo giá và hợp nhất hồ sơ | MF-05 | Tạo báo giá học phí khi đủ điều kiện; hợp nhất lead trùng có màn hình xem trước; gộp khách hàng bằng chức năng native |
| FE06 | AI-01 – Chấm xác suất chuyển đổi | MF-06 | Model nhóm tự huấn luyện, chỉ để ưu tiên chăm sóc, không tự đóng lead; có ngưỡng từ chối trả lời khi độ tin cậy thấp |
| FE07 | AI-02 – Phát hiện lead/khách trùng | MF-07 | Gợi ý top hồ sơ nghi trùng để người dùng xem trước khi gộp, không tự gộp |
| FE08 | Phân quyền | – | Nhóm quyền Nhân viên chăm sóc / Quản lý, ACL và record rule theo đội |
| FE09 | Dịch vụ AI nội bộ | – | FastAPI chạy trong Docker cùng Odoo, không gọi Internet, không dùng API AI bên thứ ba |

#### 1.1.2 Giới hạn và loại trừ

- **LI-01:** Không làm thanh toán học phí, xếp lớp, điểm danh, kế toán (ngoài phạm vi CRM).
- **LI-02:** Không làm email marketing và tự động nhập lead từ mạng xã hội.
- **LI-03:** Không có ứng dụng di động; chỉ dùng giao diện web của Odoo.
- **LI-04:** Chỉ dùng Odoo 19 Community, không dùng app Enterprise (G0-P2). Demo chạy 1 công ty (G0-P5).
- **LI-05:** Triển khai trên máy cá nhân bằng Docker, không triển khai server thật.
- **LI-06:** AI-01 huấn luyện trên dữ liệu công khai X Education (Ấn Độ); AI-02 trên benchmark Febrl (tiếng Anh) và dữ liệu tên Việt giả lập. Chưa có dữ liệu khách hàng thật nên độ chính xác khi dùng thật có thể khác (G0-A12).
- **LI-07:** Kết quả AI chỉ là gợi ý; quyết định gọi, loại hay gộp hồ sơ vẫn do nhân viên.

### 1.2 Ước lượng (Estimation)

#### 1.2.1 Phương pháp

- **Chia nhỏ công việc (WBS) từ dưới lên:** mỗi tính năng chia thành hạng mục nhỏ đủ để một người làm trong 1 sprint. Leader ước lượng, cả nhóm điều chỉnh dần theo thực tế.
- **Đơn vị:** giờ làm việc. Quy đổi **1 man-day = 4 giờ** (sinh viên vừa học vừa làm dự án).
- **Độ phức tạp:**
  - *Simple:* cấu hình hoặc dùng lại tính năng native, tài liệu theo mẫu có sẵn.
  - *Medium:* thêm field, logic, quy tắc trên model có sẵn; tài liệu cần phân tích, thiết kế.
  - *Complex:* logic nhiều bước có xung đột/đồng thời, record rule, huấn luyện AI hoặc tích hợp dịch vụ.
- **Căn cứ:** dự kiến mỗi thành viên khoảng 2 giờ/tuần, Leader khoảng 4 giờ/tuần. Nhóm có dùng công cụ AI hỗ trợ soạn tài liệu và code, nên số giờ thấp hơn so với làm hoàn toàn thủ công.
- **Lưu ý:** số giờ trong mục này là **dự kiến**, sẽ cập nhật theo thời gian làm thực tế sau mỗi sprint.

#### 1.2.2 Bảng WBS và ước lượng công sức

| STT | Hạng mục WBS | Độ phức tạp | Dự kiến (giờ) | Sprint | Phụ trách |
|---|---|---|---|---|---|
| **1** | **Quản lý dự án và môi trường** |  | **6** |  | Quân |
| 1.1 | Repo GitHub, Docker Odoo 19 + PostgreSQL 15, khung add-on `erp_crm_student` | Medium | 1,5 | S1 | Quân |
| 1.2 | Jira Scrum, quy tắc đặt tên task/commit/PR, CONTRIBUTING | Simple | 0,5 | S1 | Quân |
| 1.3 | Review và merge PR, đóng/mở sprint, báo cáo tuần (8 tuần) | Medium | 4 | S1–S8 | Quân |
| **2** | **FE01 / MF-01 – Tiếp nhận và phân công lead** |  | **6** |  | Bảo |
| 2.1 | Phân tích hiện trạng trên Odoo gốc (SRS) | Simple | 2 | S1 | Bảo |
| 2.2 | Đặc tả chi tiết, sơ đồ PlantUML, thiết kế dữ liệu, 10 test case | Medium | 1,5 | S2 | Bảo |
| 2.3 | Form tiếp nhận, consent, khóa chống trùng `erp_intake_key` | Medium | 1 | S3 | Bảo |
| 2.4 | Đánh dấu nghi trùng (email/SĐT chuẩn hóa) → `need_review` | Simple | 0,5 | S3 | Bảo |
| 2.5 | Phân công round-robin theo khóa học, hạn liên hệ đầu tiên 24 giờ | Medium | 1 | S4 | Bảo |
| **3** | **FE02 / MF-02 – Đánh giá lead và tạo cơ hội** |  | **8** |  | Huy |
| 3.1 | Phân tích hiện trạng trên Odoo gốc (SRS) | Simple | 2 | S1 | Huy |
| 3.2 | Đặc tả chi tiết, sơ đồ PlantUML, thiết kế dữ liệu, 10 test case | Medium | 2 | S2 | Huy |
| 3.3 | Tiêu chí đủ điều kiện, `action_erp_qualify()` chống bấm lặp | Medium | 2 | S3–S4 | Huy |
| 3.4 | Loại lead bắt buộc lý do (gọi Lost native) | Simple | 1 | S3–S4 | Huy |
| 3.5 | Dữ liệu demo dùng chung cho cả nhóm | Simple | 1 | S3–S4 | Huy |
| **4** | **FE03 / MF-03 – Pipeline và giai đoạn cơ hội** |  | **9** |  | Linh |
| 4.1 | Phân tích hiện trạng trên Odoo gốc (SRS) | Simple | 2 | S1 | Linh |
| 4.2 | Đặc tả chi tiết, sơ đồ PlantUML, thiết kế dữ liệu, 10 test case | Medium | 2 | S2 | Linh |
| 4.3 | 5 giai đoạn tư vấn và điều kiện vào từng giai đoạn | Medium | 2 | S3 | Linh |
| 4.4 | Wizard chuyển giai đoạn, phát hiện xung đột bằng `erp_version`, tắt kéo thả | Complex | 1,5 | S4 | Linh |
| 4.5 | Thắng/Mất có lý do, mở lại có lý do và giữ lịch sử | Simple | 0,5 | S4 | Linh |
| 4.6 | Báo cáo pipeline | Simple | 1 | S5 | Linh |
| **5** | **FE04 / MF-04 – Lập và hoàn thành hoạt động chăm sóc** |  | **9** |  | Ngân |
| 5.1 | Phân tích hiện trạng trên Odoo gốc (SRS) | Simple | 2 | S1 | Ngân |
| 5.2 | Đặc tả chi tiết, sơ đồ PlantUML, thiết kế dữ liệu, 10 test case | Medium | 2 | S2 | Ngân |
| 5.3 | Loại hoạt động bắt buộc ghi kết quả (Gọi tư vấn, Hẹn học thử) | Simple | 2 | S3 | Ngân |
| 5.4 | Cron nhắc lead quá hạn liên hệ (tối đa 1 nhắc/ngày) | Medium | 1 | S4 | Ngân |
| 5.5 | Ghi chú riêng chỉ cùng đội và Quản lý đọc được (record rule) | Medium | 1 | S4 | Ngân |
| 5.6 | Kế hoạch kiểm thử và báo cáo kiểm thử tổng | Medium | 1 | S6 | Ngân |
| **6** | **FE05 / MF-05 – Bàn giao báo giá và hợp nhất hồ sơ** |  | **10,5** |  | Phúc |
| 6.1 | Phân tích hiện trạng trên Odoo gốc (SRS) | Simple | 2 | S1 | Phúc |
| 6.2 | Đặc tả chi tiết, sơ đồ PlantUML, thiết kế dữ liệu, 10 test case | Medium | 2 | S2 | Phúc |
| 6.3 | Điều kiện bàn giao, tạo báo giá học phí (`sale_crm`) | Medium | 2 | S3 | Phúc |
| 6.4 | Hợp nhất lead có xem trước, phân quyền gộp | Complex | 3 | S4–S5 | Phúc |
| 6.5 | Gộp khách hàng bằng Merge Contacts native (chỉ Quản lý) | Simple | 0,5 | S4 | Phúc |
| 6.6 | Hướng dẫn triển khai và hướng dẫn sử dụng tổng | Medium | 1 | S7 | Phúc |
| **7** | **FE06 / MF-06 – AI-01 Chấm xác suất chuyển đổi lead** |  | **7,5** |  | Quân |
| 7.1 | Dữ liệu, manifest, EDA, chia tập theo thời gian | Medium | 1 | S1 | Quân |
| 7.2 | Kiểm tra rò rỉ, 2 baseline, 3 rolling fold, khóa protocol | Medium | 2 | S2 | Quân |
| 7.3 | Model đề xuất + calibration + giải thích, 2 ablation | Complex | 2 | S3 | Quân |
| 7.4 | Field AI trong Odoo, hiển thị điểm cho tư vấn viên | Medium | 1,5 | S3 | Quân |
| 7.5 | Mở test 1 lần, phân tích ≥ 20 lỗi, model card | Medium | 1 | S6–S7 | Quân |
| **8** | **FE07 / MF-07 – AI-02 Phát hiện lead/khách trùng** |  | **5,5** |  | Quân |
| 8.1 | Febrl: chia tập theo thực thể, blocking, cặp có nhãn | Medium | 1 | S1–S2 | Quân |
| 8.2 | Dữ liệu tên Việt giả lập, 40 ca khó soạn riêng | Medium | 1 | S2 | Quân |
| 8.3 | Model xếp hạng cặp + ngưỡng abstain, 2 ablation | Complex | 1,5 | S4 | Quân |
| 8.4 | Nối gợi ý trùng vào màn hình xem trước gộp (MF-05) | Medium | 1 | S5 | Quân |
| 8.5 | Mở test 1 lần, phân tích ≥ 20 lỗi, model card | Medium | 1 | S6–S7 | Quân |
| **9** | **Tích hợp AI vào Odoo** |  | **5** |  | Quân |
| 9.1 | Dịch vụ FastAPI nội bộ trong Docker, chặn Internet | Complex | 2 | S4 | Quân |
| 9.2 | Vòng đời đề xuất AI: cron, duyệt/từ chối/hết hiệu lực | Complex | 2 | S5 | Quân |
| 9.3 | Test tự động AI, 60 ca tích hợp, đo hiệu năng | Medium | 1 | S5–S6 | Quân |
| **10** | **Phân quyền và bảo mật** |  | **2** |  | Bảo |
| 10.1 | Nhóm quyền, ACL, record rule theo đội | Complex | 1 | S3–S4 | Bảo |
| 10.2 | Ma trận phân quyền và test phân quyền | Medium | 1 | S2, S4 | Bảo |
| **11** | **Kiểm thử và sửa lỗi** |  | **26** |  | Cả nhóm |
| 11.1 | Chạy chéo test case thủ công 5 luồng (≥ 50 ca) | Medium | 11 | S6 | Cả nhóm |
| 11.2 | Test tự động Odoo cho các luồng | Medium | 7,5 | S5 | Cả nhóm |
| 11.3 | Hồi quy toàn hệ thống, sửa lỗi | Medium | 4,5 | S7 | Cả nhóm |
| 11.4 | Kiểm tra cài đặt từ bản clone sạch | Simple | 3 | S8 | Cả nhóm |
| **12** | **Tài liệu, báo cáo và nghiệm thu** |  | **17,5** |  | Cả nhóm |
| 12.1 | SRS, kiến trúc, tài liệu thiết kế tổng hợp | Medium | 3 | S7 | Cả nhóm |
| 12.2 | Báo cáo tổng kết | Medium | 4 | S7 | Cả nhóm |
| 12.3 | Slide, video demo, tổng duyệt | Medium | 10,5 | S8 | Cả nhóm |
| | **TỔNG DỰ KIẾN** | | **112** | | |

Có 53 hạng mục: 14 Simple, 32 Medium, 7 Complex. Tổng **112 giờ, tương đương 28 man-day**.

#### 1.2.3 Phân bổ theo sprint

Sprint dài 1 tuần, từ thứ Tư đến thứ Ba (G0-T1).

| Sprint | Thời gian | Trọng tâm | Dự kiến (giờ) | Thực tế (giờ, ước tính) |
|---|---|---|---|---|
| S1 | 16/12 – 22/12/2026 | Khởi động, phân tích hiện trạng, dữ liệu AI | 14 | khoảng 14 |
| S2 | 23/12 – 29/12/2026 | Đặc tả, sơ đồ, thiết kế dữ liệu, test case; baseline AI | 14 | khoảng 14 |
| S3 | 30/12/2026 – 05/01/2027 | Code phần 1 các luồng, phân quyền, model AI-01 | 14 | |
| S4 | 06/01 – 12/01/2027 | Code phần 2, model AI-02, dịch vụ AI | 14 | |
| S5 | 13/01 – 19/01/2027 | Tích hợp AI vào Odoo, hợp nhất có xem trước, test tự động | 14 | |
| S6 | 20/01 – 26/01/2027 | Kiểm thử chéo, mở test AI, 60 ca tích hợp | 14 | |
| S7 | 27/01 – 02/02/2027 | Hồi quy, model card, tài liệu, báo cáo tổng kết | 14 | |
| S8 | 03/02 – 04/02/2027 | Kiểm tra từ clone sạch, slide, demo, nghiệm thu | 14 | |
| **Tổng** | | | **112** | |

Cột "Thực tế" do nhóm trưởng ước tính khi đóng sprint, nhóm không bấm giờ từng việc. Sprint 1 và Sprint 2: mỗi thành viên khoảng 2 giờ, Leader khoảng 4 giờ, có AI hỗ trợ. Khối lượng dự kiến chia đều mỗi tuần. Sprint 3–5 khó nhất vì có 7 hạng mục Complex: phân quyền, chuyển giai đoạn, hợp nhất hồ sơ, model AI và dịch vụ AI. Sprint 8 chỉ có 2 ngày do trùng Tết (G0-T5), nên phần slide và demo cần chuẩn bị từ cuối Sprint 7.

#### 1.2.4 Phân bổ theo thành viên

| Thành viên | Hạng mục riêng (giờ) | Phần chung (giờ) | Tổng dự kiến (giờ) | Giờ/tuần |
|---|---|---|---|---|
| Quân | 24 | 8 | 32 | 4 |
| Bảo | 8 | 8 | 16 | 2 |
| Huy | 8 | 8 | 16 | 2 |
| Linh | 9 | 7 | 16 | 2 |
| Ngân | 9 | 7 | 16 | 2 |
| Phúc | 10,5 | 5,5 | 16 | 2 |
| **Tổng** | **68,5** | **43,5** | **112** | **14** |

**Nhận xét:** Leader dự kiến làm gấp đôi các bạn khác vì kiêm quản lý repo, review và toàn bộ phần AI. Từ Sprint 5 các thành viên nhận thêm phần kiểm thử chéo và tài liệu ở mục 11, 12.

#### 1.2.5 Giả định

- Mỗi thành viên dành khoảng 2 giờ/tuần, Leader khoảng 4 giờ/tuần.
- Không thay đổi đề bài và các quyết định đã chốt ở G0 sau Sprint 2.
- Môi trường Docker chạy ổn định trên máy của cả 6 người.
- Không tính thời gian học Odoo/Python ban đầu và các buổi học trên lớp.

#### 1.2.6 Theo dõi ước lượng

- Mỗi task Jira ghi ước lượng (Original Estimate) theo bảng 1.2.2; cuối sprint nhóm trưởng ước tính giờ thực tế vào bảng 1.2.3 và so sánh.
- Nếu một hạng mục vượt quá 50% so với ước lượng thì báo Leader ngay để chia lại việc hoặc chuyển phần chưa xong sang sprint sau.

### 1.3 Mục tiêu dự án (Project Objectives)

**Mục tiêu bàn giao:** hoàn thành 7 luồng MF-01 → MF-07 trong 8 sprint, nộp bản cuối trước **23:59 thứ Năm 04/02/2027**; đạt đủ 7 tiêu chí chấp nhận CRM-AC-01 → 07; hai chức năng AI đạt ngưỡng trong `docs/ai/experiment_protocol.md` (AI-01: Macro-F1 ≥ 0,75, ECE ≤ 0,10; AI-02: NDCG@5 ≥ 0,65, Recall@5 ≥ 0,80).

**Mục tiêu chất lượng theo từng mức kiểm thử:**

| # | Mức | Độ bao phủ | Số lỗi cho phép khi kết thúc | Ghi chú |
|---|---|---|---|---|
| 1 | Review | 100% tài liệu và Pull Request được Leader review trước khi merge | – | Gửi group trước, mở PR sau (`CONTRIBUTING.md` mục 1.3) |
| 2 | Test tự động trong Odoo | Mỗi luồng có test cho đường chính, ngoại lệ, phân quyền, chống trùng | 0 failed, 0 error | `TransactionCase`, chạy trước mỗi lần merge |
| 3 | Kiểm thử thủ công | ≥ 10 test case mỗi luồng (≥ 50 ca) | ≥ 90% đạt; ca không đạt có bug trên Jira | `docs/test-cases/` |
| 4 | Kiểm thử chéo | 100% luồng được người khác chạy lại | 0 lỗi nghiêm trọng | Phân công ở `docs/test-plan.md` mục 5 |
| 5 | Tích hợp AI | 30 ca mỗi chức năng AI (60 ca) | 0 lỗi làm sai dữ liệu Odoo | `docs/ai/integration_cases_ai0X.md` |
| 6 | Hồi quy | Toàn bộ test tự động trên database sạch | 0 failed, 0 error | Tuần 7, sau khi khóa code |
| 7 | Nghiệm thu | Demo 7 luồng từ bản clone sạch | 0 lỗi chặn demo | Tuần 8 |

### 1.4 Rủi ro (Project Risks)

| # | Rủi ro | Ảnh hưởng | Khả năng | Cách xử lý |
|---|---|---|---|---|
| 1 | Leader quá tải (vừa quản lý, review vừa làm toàn bộ AI, ~4 giờ/tuần, gấp đôi thành viên khác) | Cao | Cao | Kế hoạch AI theo từng ngày; từ Sprint 5 chuyển kiểm thử chéo và tài liệu cho thành viên; Ngân và Phúc hỗ trợ hồi quy |
| 2 | Thành viên chưa quen Git/fork/PR, đẩy nhầm file (đã xảy ra ở Sprint 1) | Trung bình | Cao | Gửi gói file đúng cho từng người; Leader kiểm tra tab "Files changed" trước khi merge; main được bảo vệ, bắt buộc qua PR |
| 3 | Nộp sát hạn chót, Leader không kịp review | Trung bình | Cao | Nhắc trên group từ thứ Sáu; mốc 22:00 Chủ nhật được mở PR khi chưa chốt; ghi đúng hạn/trễ vào báo cáo tuần |
| 4 | Sprint 8 trùng Tết Nguyên đán (06/02/2027) | Cao | Chắc chắn | Dời hạn Sprint 8 lên thứ Năm 04/02 (G0-T5); khóa code cuối Sprint 7 |
| 5 | Môi trường Docker/database mỗi máy khác nhau (ngôn ngữ, dữ liệu demo) | Trung bình | Trung bình | Thống nhất database English (US), không dữ liệu demo của Odoo (G0-P6); hướng dẫn cài chung; tạo lại database sạch trước Sprint 3 |
| 6 | Nhiều người cùng sửa file dùng chung (`__manifest__.py`, file phân quyền) gây xung đột | Trung bình | Trung bình | Quy định file dùng chung ở `docs/architecture.md` mục 4.4; Leader gộp phần chung |
| 7 | Model AI không vượt baseline đủ 5 điểm % | Trung bình | Trung bình | Tiêu chí so sánh khai báo trước khi train (protocol mục 5); báo cáo trung thực kèm ablation và phân tích lỗi |
| 8 | Giảng viên thay đổi hoặc bổ sung yêu cầu | Trung bình | Thấp | Chốt quyết định ở G0; mọi thay đổi ghi lịch sử phiên bản tài liệu và nhật ký protocol |
| 9 | Lộ mật khẩu, file `.env` hoặc dữ liệu cá nhân lên GitHub | Cao | Thấp | `.gitignore`; tiêu chí hoàn thành mục 5 trong `CONTRIBUTING.md`; Leader rà PR; chỉ dùng dữ liệu giả lập |

---

## 2. Cách quản lý (Management Approach)

### 2.1 Quy trình dự án

- Áp dụng **Scrum**: sprint dài **1 tuần**, từ thứ Tư (buổi học) đến thứ Ba; tổng 8 sprint (16/12/2026 → 04/02/2027). Lịch chi tiết ở `CONTRIBUTING.md` mục 1.2.
- **Các giai đoạn:**
  - Sprint 1: khởi động, phân tích hiện trạng 5 luồng trên Odoo gốc, khảo sát dữ liệu AI.
  - Sprint 2: chốt G0, đặc tả chi tiết, sơ đồ, thiết kế dữ liệu, test case; baseline AI.
  - Sprint 3–4: lập trình các luồng, phân quyền, model AI, dịch vụ AI.
  - Sprint 5: tích hợp AI vào Odoo, test tự động.
  - Sprint 6: kiểm thử chéo, mở tập test AI, 60 ca tích hợp.
  - Sprint 7: hồi quy, khóa code, tài liệu, báo cáo tổng kết.
  - Sprint 8: kiểm tra từ bản clone sạch, slide, demo, nghiệm thu.
- **Các hoạt động Scrum (điều chỉnh cho sinh viên):**
  - Sprint Planning: thứ Tư trên lớp, Leader tạo sẵn task trên Jira.
  - Thay họp hằng ngày bằng cập nhật trạng thái task trên Jira và trao đổi trên group chat.
  - Sprint Review: sáng thứ Hai Leader review và merge PR; thứ Ba báo cáo tuần với giảng viên.
  - Retrospective: mục "Vấn đề, rủi ro" trong báo cáo tuần.
- **Artefact:** Product Backlog và Sprint Backlog trên Jira (`CNPMNA`), board, Increment là các PR đã merge vào `main`, báo cáo tuần.
- **Trạng thái task:** To Do → Assigned → In Progress → Review → Test → Done; tiêu chí Done ở `CONTRIBUTING.md` mục 1.4.

### 2.2 Quản lý chất lượng

- **Phòng lỗi:** chốt chính sách ở G0 trước khi code; đặt tên field/model theo `docs/architecture.md`; quy tắc code Odoo 19 ở `CONTRIBUTING.md` mục 5; quy tắc nghiệp vụ và câu thông báo thống nhất ở `docs/SRS.md` mục 10.
- **Review:** gửi group trước, Leader chốt rồi mới mở PR; Leader review từng PR (đúng file, đúng tên, đúng mẫu) trước khi squash merge.
- **Test tự động:** `TransactionCase` cho từng luồng; phải chạy đạt trước khi merge.
- **Kiểm thử thủ công và kiểm thử chéo:** theo `docs/test-plan.md`.
- **AI:** protocol khóa trước khi train; tập test chỉ mở 1 lần; báo cáo CI 95%, slice, ≥ 20 lỗi phân tích.
- **Nghiệm thu:** chạy lại từ bản clone sạch theo hướng dẫn triển khai.

### 2.3 Kế hoạch đào tạo

| Nội dung | Người học | Thời điểm, thời lượng | Được miễn khi |
|---|---|---|---|
| Docker Desktop + Odoo 19 trên Windows | Cả nhóm | Tuần 1, 0,5 ngày | Đã tự cài chạy được Odoo bằng Docker |
| Git: fork, nhánh, commit, Pull Request | Cả nhóm | Tuần 1, 0,5 ngày | Đã từng mở PR trên GitHub |
| Thao tác CRM native của Odoo | Cả nhóm | Tuần 1 (học qua task phân tích hiện trạng) | – |
| PlantUML: use case, activity, sequence, state | Cả nhóm | Tuần 2, 0,5 ngày | Đã vẽ PlantUML ở môn Phân tích thiết kế |
| Phát triển module Odoo 19: kế thừa model, view XML, phân quyền | Bảo, Huy, Linh, Ngân, Phúc | Tuần 2–3, 1 ngày | Đã viết module Odoo trước đó |
| Test tự động Odoo (`TransactionCase`) | Bảo, Huy, Linh, Ngân, Phúc | Tuần 4, 0,5 ngày | Đã viết unit test Python |
| scikit-learn, đánh giá model, chia dữ liệu chống rò rỉ | Quân | Tuần 1–2, tự học | – |
| FastAPI, mạng Docker nội bộ | Quân | Tuần 4, 0,5 ngày | Đã làm API bằng FastAPI |

Tài liệu học: `CONTRIBUTING.md`, hướng dẫn cài đặt riêng cho từng bạn, tài liệu thực hành Odoo 19 của giảng viên, Odoo 19 Developer Documentation.

---

## 3. Sản phẩm bàn giao (Project Deliverables)

| # | Sản phẩm | Hạn | Ghi chú |
|---|---|---|---|
| 1 | Repo, môi trường Docker, quy trình làm việc, Jira | Sprint 1 – 22/12/2026 | Đã xong |
| 2 | SRS bản đầu, phân tích hiện trạng 5 luồng | Sprint 1 – 22/12/2026 | Đã xong |
| 3 | G0 chốt, protocol AI khóa, kế hoạch quản lý dự án | Sprint 2 – 29/12/2026 | Đã xong |
| 4 | Đặc tả chi tiết, sơ đồ, thiết kế dữ liệu, test case 5 luồng | Sprint 2 – 29/12/2026 | Đã xong |
| 5 | Code phần 1 các luồng, phân quyền, model AI-01 | Sprint 3 – 05/01/2027 | |
| 6 | Code phần 2, model AI-02, dịch vụ AI nội bộ | Sprint 4 – 12/01/2027 | |
| 7 | Tích hợp AI vào Odoo, test tự động | Sprint 5 – 19/01/2027 | |
| 8 | Kết quả kiểm thử chéo, 60 ca tích hợp AI, phân tích lỗi AI | Sprint 6 – 26/01/2027 | |
| 9 | Khóa code, model card, hướng dẫn triển khai và sử dụng, báo cáo kiểm thử | Sprint 7 – 02/02/2027 | Khóa code CN 31/01 |
| 10 | Gói nộp cuối: repo chạy được từ clone sạch, báo cáo tổng kết, slide, video demo | Sprint 8 – 04/02/2027 | Dời sớm vì Tết |

---

## 4. Phân công trách nhiệm (Responsibility Assignments)

Ký hiệu: **D** – Làm chính · **R** – Review/duyệt · **S** – Hỗ trợ · **I** – Được thông báo

| Công việc | Quân | Bảo | Huy | Linh | Ngân | Phúc |
|---|---|---|---|---|---|---|
| Lập kế hoạch, theo dõi tiến độ, báo cáo tuần | D | I | I | I | I | I |
| Repo, môi trường, Jira | D | I | I | I | I | I |
| SRS phần chung, kiến trúc | D | S | S | S | S | S |
| Phân tích, đặc tả, thiết kế MF-01 + phân quyền | R | D | I | I | I | I |
| Phân tích, đặc tả, thiết kế MF-02 + dữ liệu demo | R | I | D | I | I | I |
| Phân tích, đặc tả, thiết kế MF-03 | R | I | I | D | I | I |
| Phân tích, đặc tả, thiết kế MF-04 | R | I | I | I | D | I |
| Phân tích, đặc tả, thiết kế MF-05 | R | I | I | I | I | D |
| Lập trình luồng của mình | R | D | D | D | D | D |
| AI-01, AI-02, dịch vụ AI, tích hợp AI | D | I | I | I | I | I |
| Kế hoạch kiểm thử, báo cáo kiểm thử | R | S | S | S | D | S |
| Kiểm thử chéo | R | D | D | D | D | D |
| Hồi quy toàn hệ thống | D | S | S | S | D | S |
| Hướng dẫn triển khai, hướng dẫn sử dụng | R | S | S | S | S | D |
| Báo cáo tổng kết, slide, demo | D | S | S | S | S | S |

---

## 5. Trao đổi trong dự án (Project Communications)

| Hoạt động | Người tham gia | Mục đích | Thời điểm | Hình thức |
|---|---|---|---|---|
| Buổi học, mở sprint | Cả nhóm + giảng viên | Nhận task sprint mới, hỏi đáp, nhận góp ý | Thứ Tư hằng tuần | Trực tiếp trên lớp |
| Cập nhật task | Từng thành viên | Cho cả nhóm thấy tiến độ | Mỗi khi đổi trạng thái | Jira board `CNPMNA` |
| Gửi bài trước khi mở PR | Thành viên → Leader | Leader góp ý, chốt trước khi lên GitHub | Khi xong task, chậm nhất CN 23:59 | Group chat (link nhánh, ảnh, checklist) |
| Review và merge | Leader + người làm | Kiểm tra file, nội dung, đặt tên | Sáng thứ Hai | Bình luận trên Pull Request GitHub |
| Báo cáo tuần | Leader → giảng viên | Báo kết quả, vấn đề, kế hoạch sprint sau | Thứ Ba | `docs/reports/weekly/` trên GitHub |
| Chốt quyết định | Cả nhóm | Thống nhất chính sách nghiệp vụ, AI | Khi phát sinh | Group chat, ghi vào `docs/G0_decisions.md` |
| Xử lý sự cố gấp | Người liên quan | Gỡ lỗi môi trường, xung đột merge | Khi cần | Group chat hoặc gọi điện |
| Tổng duyệt demo | Cả nhóm | Chạy thử toàn bộ, canh giờ, chuẩn bị hỏi đáp | Sprint 8, trước buổi bảo vệ | Trực tiếp |

---

## 6. Quản lý cấu hình (Configuration Management)

### 6.1 Quản lý tài liệu

- Tài liệu kỹ thuật viết bằng Markdown, lưu cùng code trong thư mục `docs/` của repo. Mỗi thay đổi đi qua Pull Request nên có lịch sử và người sửa.
- Mỗi tài liệu chính có bảng **Lịch sử phiên bản**; protocol AI có **nhật ký thay đổi** riêng.
- Phân công chi tiết từng tuần để file Word riêng của nhóm, không đưa lên GitHub.
- Báo cáo tuần để ở `docs/reports/weekly/` để giảng viên xem trực tiếp trên GitHub.

### 6.2 Quản lý mã nguồn

- Repo gốc: `3110tranminhquan-pixel/odoo-crm-a-academy`. Nhánh `main` được bảo vệ: chỉ cập nhật qua Pull Request, cấm force push và xóa nhánh.
- Thành viên làm trên **fork** của mình, mỗi task một nhánh theo dạng `w<tuần>-<luồng>-<mô-tả>` (ví dụ `w2-mf02-thiet-ke`).
- Đặt tên task, commit, PR: `CNPMNA-xx <HẠNG MỤC> <MÃ LUỒNG> – <Nội dung>`, hạng mục gồm SETUP, SRS, DESIGN, DEV, TEST, DOC, RELEASE, AI, BUG (`CONTRIBUTING.md` mục 1.6).
- Leader review rồi **squash merge** để mỗi task là 1 commit trên `main`.
- Chưa dùng CI tự động; người làm và Leader chạy test tự động bằng lệnh ở `CONTRIBUTING.md` mục 6.2 trước khi merge.
- Không commit `.env`, `config/odoo.conf`, file database, dữ liệu gốc của AI (đã chặn bằng `.gitignore`).

### 6.3 Công cụ và hạ tầng

| Hạng mục | Công cụ |
|---|---|
| Nền tảng | Odoo 19.0 Community, PostgreSQL 15 |
| Môi trường chạy | Docker Desktop, Docker Compose (Windows 10/11) |
| Ngôn ngữ | Python, XML (view Odoo) |
| AI | Python 3.11, pandas, scikit-learn, recordlinkage, FastAPI |
| Soạn thảo | VS Code |
| Sơ đồ | PlantUML |
| Quản lý mã nguồn | Git, GitHub (fork + Pull Request) |
| Quản lý công việc | Jira Software (Scrum) |
| Trao đổi | Group chat của nhóm, buổi học thứ Tư |
| Tài liệu | Markdown trong repo; Word cho tài liệu nội bộ |
| Nộp báo cáo tuần | GitHub, thư mục `docs/reports/weekly/` |

---

## Lịch sử phiên bản

| Phiên bản | Ngày | Người sửa | Nội dung |
|---|---|---|---|
| 1.0 | 23/12/2026 | Trần Minh Quân | Bản đầu: phạm vi, ước lượng, mục tiêu, rủi ro, quy trình, đào tạo, sản phẩm bàn giao, phân công, trao đổi, quản lý cấu hình |
| 1.1 | 29/12/2026 | Trần Minh Quân | Chỉnh giờ làm dự kiến theo sprint và thành viên, thêm cột giờ thực tế; báo cáo tuần chuyển sang GitHub |
