# Kiến trúc hệ thống – CRM A-Academy (Nhóm A)

**Phiên bản:** 0.1 (khởi tạo Tuần 1) · **Ngày:** 17/12/2026 · **Người phụ trách tài liệu:** Trần Minh Quân

> Tài liệu này là **bản thiết kế chung**. Mọi người code theo đúng tên field, tên model, tên file ở mục 4. Muốn đổi tên hoặc thêm field ngoài danh sách thì phải hỏi trong group và được Leader đồng ý, sau đó cập nhật lại file này trong cùng PR.

---

## 1. Tổng quan

Hệ thống là phân hệ **CRM** chạy trên **Odoo 19.0 Community** cho một trung tâm đào tạo giả lập tên **A-Academy** (dạy tiếng Anh, IELTS/TOEIC, tin học văn phòng, lập trình). Nhóm **không viết lại CRM từ đầu** mà kế thừa model `crm.lead` có sẵn của Odoo và viết thêm phần còn thiếu trong một add-on duy nhất: `erp_crm_student`.

```
┌──────────────────────────── Máy của mỗi thành viên (Docker Desktop) ────────────────────────────┐
│                                                                                                   │
│   Trình duyệt ──► http://localhost:8069                                                          │
│                        │                                                                          │
│              ┌─────────▼──────────┐   mạng default    ┌───────────────────┐                      │
│              │  web (odoo:19.0)   │──────────────────►│ db (postgres:15)  │                      │
│              │  + custom_addons/  │                   └───────────────────┘                      │
│              │    erp_crm_student │                                                              │
│              └─────────┬──────────┘                                                              │
│                        │ mạng ai_internal (internal: true → KHÔNG ra Internet)  [thêm ở Tuần 4]  │
│              ┌─────────▼──────────┐                                                              │
│              │  ai (FastAPI)      │  model tự train: AI-01 chấm điểm lead, AI-02 tìm trùng       │
│              │  models/*.joblib   │                                                              │
│              └────────────────────┘                                                              │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘
```

| Thành phần | Công nghệ | Ghi chú |
|---|---|---|
| ERP | Odoo 19.0 Community (image `odoo:19.0`) | Không dùng tính năng Enterprise/Studio |
| CSDL | PostgreSQL 15 (image `postgres:15`) | Chỉ truy cập qua ORM, không SQL tay |
| Add-on | `custom_addons/erp_crm_student` | Phụ thuộc `crm`, `sale_crm` |
| Dịch vụ AI | Python 3.11, FastAPI, scikit-learn | Chạy nội bộ, cấm gọi API bên thứ ba |
| Quản lý mã nguồn | GitHub (repo gốc của Leader + fork của thành viên) | Chỉ Leader merge |
| Quản lý công việc | Jira space "Công nghệ phần mềm Nhóm A", key `CNPMNA`, Scrum 1 tuần/sprint | |

---

## 2. Nguyên tắc thiết kế (bắt buộc)

1. **Dùng native trước, custom sau.** Cái gì Odoo đã có (lead, cơ hội, giai đoạn, hoạt động, gộp lead, báo giá từ cơ hội) thì dùng lại qua `_inherit`. Chỉ viết thêm phần đề bài yêu cầu mà Odoo chưa có.
2. **Không sửa code gốc Odoo**, không copy file của Odoo vào add-on để sửa.
3. **Không tạo bảng lead song song.** Mọi dữ liệu lead/cơ hội nằm trên `crm.lead`.
4. **Không ghi đè field `state` hay trạng thái core** bằng giá trị lạ. Trạng thái riêng của nhóm dùng field riêng (ví dụ `erp_qualification_state`).
5. **Kiểm tra quyền ở server** (ACL, record rule, kiểm tra trong method). Ẩn nút trên giao diện không được tính là phân quyền.
6. **Không dùng `sudo()`** để né lỗi quyền.
7. **Chống trùng (idempotency)** bằng khóa nghiệp vụ + ràng buộc UNIQUE trong CSDL (`models.Constraint`), không chỉ kiểm tra bằng `search` trước khi tạo.
8. **Không tự `env.cr.commit()`** trong code nghiệp vụ.
9. **Lưu vết**: thao tác nhạy cảm (chuyển giai đoạn, loại lead, gộp, bàn giao, chấp nhận gợi ý AI) phải lưu người làm, thời gian, trước/sau, lý do.
10. **AI chỉ đề xuất**, người dùng duyệt mới áp dụng. AI không được tự chuyển trạng thái, tự đóng lead, tự gộp hay xóa hồ sơ.

---

## 3. Bối cảnh nghiệp vụ và ánh xạ sang Odoo

| Khái niệm ở A-Academy | Đối tượng Odoo | Ghi chú |
|---|---|---|
| Người đăng ký tư vấn (học viên/phụ huynh) | `crm.lead` với `type = 'lead'` | Bật Settings → CRM → Leads |
| Học viên tiềm năng cho một khóa | `crm.lead` với `type = 'opportunity'` | Tạo bằng chuyển đổi lead (MF-02) |
| Khách hàng (người đóng học phí) | `res.partner` | |
| Nguồn lead (Facebook, website, giới thiệu, hội thảo...) | `utm.source` qua field `source_id` | |
| Khóa học quan tâm | field mới `erp_course_interest` | MF-01 sở hữu |
| Giai đoạn tư vấn | `crm.stage` | MF-03 tạo dữ liệu giai đoạn |
| Cuộc gọi, hẹn học thử, nhắc học phí | `mail.activity` | MF-04 |
| Báo giá học phí | `sale.order` liên kết `opportunity_id` (module `sale_crm`) | MF-05 |
| Khóa học (sản phẩm) | `product.product` | MF-05 tạo dữ liệu demo |
| Lý do mất lead | `crm.lost.reason` | MF-03 tạo dữ liệu |
| Đội tư vấn | `crm.team` | MF-01 dùng để phân công |

---

## 4. Bản đồ file, field và người phụ trách

### 4.1 Cấu trúc add-on

```
custom_addons/erp_crm_student/
├── __init__.py                  # dùng chung (đã có sẵn, không cần sửa)
├── __manifest__.py              # dùng chung: mỗi người chỉ thêm dòng vào khối tên mình
├── models/
│   ├── __init__.py              # dùng chung: mỗi người chỉ thêm import vào khối tên mình
│   ├── mf01_*.py  (Bảo)   mf02_*.py (Huy)   mf03_*.py (Linh)
│   ├── mf04_*.py  (Ngân)  mf05_*.py (Phúc)  ai_*.py   (Quân)
├── wizard/
│   ├── __init__.py              # dùng chung, giống models/__init__.py
│   └── mf0X_*.py / ai_*.py
├── views/        mf0X_*_views.xml, ai_*_views.xml (menu của luồng nào đặt trong file view của luồng đó)
├── security/
│   ├── groups.xml               # nhóm quyền chung (Leader tạo sẵn, Bảo phụ trách)
│   ├── mf0X/ir.model.access.csv # mỗi luồng 1 thư mục riêng để không đụng nhau
│   └── mf0X_rules.xml           # record rules của từng luồng
├── data/         mf0X_*.xml     # dữ liệu cấu hình (giai đoạn, loại hoạt động, cron...)
├── demo/         mf0X_demo.xml  # dữ liệu giả để demo
└── tests/
    ├── __init__.py              # dùng chung
    └── test_mf0X_*.py
```

**Quy ước đặt tên**

| Loại | Quy ước | Ví dụ |
|---|---|---|
| Field mới trên model có sẵn | tiền tố `erp_` | `erp_source_ref` |
| Model mới | `erp.crm.<tên>` | `erp.crm.stage.history` |
| Tên class Python | PascalCase | `ErpCrmStageHistory` |
| XML ID | tiền tố `mf0X_` hoặc `ai_` | `mf03_view_stage_history_list` |
| Tham số hệ thống | `erp_crm_student.<tên>` | `erp_crm_student.first_contact_hours` |
| Phương thức nút bấm | `action_erp_<động từ>` | `action_erp_qualify` |

### 4.2 Bảng thiết kế theo luồng

#### MF-01 – Tiếp nhận và phân công lead · **Mai Hoàng Bảo**

| Thành phần | Tên | Kiểu / mô tả |
|---|---|---|
| Field `crm.lead` | `erp_source_ref` | Char – mã định danh ở nguồn (mã form, mã dòng file import) |
| Field `crm.lead` | `erp_intake_key` | Char, compute + store, index – `"<source_id.id>:<erp_source_ref>"`; rỗng nếu thiếu 1 trong 2 |
| Ràng buộc | `_erp_intake_key_uniq` | `models.Constraint("UNIQUE(erp_intake_key)", ...)` – chống tạo trùng khi nhập lại |
| Field `crm.lead` | `erp_course_interest` | Selection: `tieng_anh_giao_tiep`, `ielts`, `toeic`, `tin_hoc_van_phong`, `lap_trinh`, `khac` – **field dùng chung**, chỉ Bảo được khai báo |
| Field `crm.lead` | `erp_consent_contact` | Boolean – đồng ý cho liên hệ |
| Field `crm.lead` | `erp_first_contact_deadline` | Datetime – hạn liên hệ đầu tiên |
| Field `crm.lead` | `erp_dup_review_state` | Selection: `none`, `need_review`, `reviewed` |
| Model mới | `erp.crm.assign.rule` | Quy tắc phân công: `name`, `sequence`, `course_interest`, `team_id`, `user_ids`, `last_user_id`, `active` |
| Phương thức | `erp_intake_lead(vals)` (`@api.model`) | Tạo lead có chống trùng: có `erp_intake_key` rồi thì trả về lead cũ |
| Phương thức | `_erp_assign_lead()` | Áp quy tắc phân công, xoay vòng người nhận, tạo hoạt động "Liên hệ lần đầu". Gọi tự động khi tạo lead có `erp_source_ref` (Odoo mặc định `user_id` = người tạo nên không dựa vào "chưa có người phụ trách") |
| Tham số | `erp_crm_student.first_contact_hours` | Mặc định 24 (chờ chốt G0) |
| Nhóm quyền | `security/groups.xml` | `group_crm_care` (Nhân viên chăm sóc) – Leader tạo sẵn, Bảo phụ trách từ Tuần 2; xem `docs/security-matrix.md` |
| File | `models/mf01_crm_lead.py`, `models/mf01_assign_rule.py`, `views/mf01_crm_lead_views.xml`, `views/mf01_assign_rule_views.xml`, `security/mf01/ir.model.access.csv`, `data/mf01_params.xml`, `demo/mf01_demo.xml`, `tests/test_mf01_lead_intake.py` |

#### MF-02 – Đánh giá lead và tạo cơ hội · **Phạm Nhật Huy**

| Thành phần | Tên | Kiểu / mô tả |
|---|---|---|
| Field `crm.lead` | `erp_qualification_state` | Selection: `pending` (mặc định), `qualified`, `disqualified` |
| Field `crm.lead` | `erp_need_note` | Text – nhu cầu học |
| Field `crm.lead` | `erp_expected_start` | Date – thời điểm muốn bắt đầu học |
| Field `crm.lead` | `erp_fit_level` | Selection: `low`, `medium`, `high` – mức phù hợp do nhân viên đánh giá |
| Field `crm.lead` | `erp_disqualify_reason` | Text – lý do loại |
| Field `crm.lead` | `erp_qualified_by`, `erp_qualified_date` | Many2one `res.users`, Datetime |
| Phương thức | `action_erp_qualify()` | Kiểm tra checklist → gọi chuyển đổi native (`_find_matching_partner`, `_handle_partner_assignment`, `convert_opportunity`) → chống chuyển lặp |
| Wizard | `erp.crm.disqualify.wizard` | Bắt buộc nhập lý do, gọi `action_set_lost` native kèm `lost_reason_id` |
| Tham số | `erp_crm_student.qualify_required_fields` | Danh sách field bắt buộc (chờ chốt G0) |
| File | `models/mf02_crm_lead.py`, `wizard/mf02_disqualify_wizard.py`, `views/mf02_crm_lead_views.xml`, `views/mf02_disqualify_wizard_views.xml`, `security/mf02/ir.model.access.csv`, `data/mf02_params.xml`, `demo/mf02_demo.xml`, `tests/test_mf02_qualify.py` |

#### MF-03 – Pipeline và giai đoạn cơ hội · **Nguyễn Tấn Linh**

| Thành phần | Tên | Kiểu / mô tả |
|---|---|---|
| Dữ liệu `crm.stage` | 5 giai đoạn | Đổi tên 4 giai đoạn native bằng `<function model="crm.stage" name="write">`: `crm.stage_lead1` → Mới, `crm.stage_lead2` → Đã tư vấn, `crm.stage_lead3` → Học thử, `crm.stage_lead4` → Chốt đăng ký (`is_won`); tạo mới `mf03_stage_quotation` = Báo giá học phí (sequence 4) |
| Dữ liệu `crm.lost.reason` | Lý do mất | Học phí cao, Chọn trung tâm khác, Lịch học không phù hợp, Không liên lạc được, Chưa có nhu cầu |
| Field `crm.stage` | `erp_required_field_names` | Char – tên field bắt buộc trước khi vào giai đoạn, cách nhau dấu phẩy |
| Field `crm.lead` | `erp_version` | Integer, mặc định 1 – tăng mỗi lần đổi giai đoạn (khóa lạc quan) |
| Field `crm.lead` | `erp_trial_date` | Date – ngày học thử |
| Field `crm.lead` | `erp_won_evidence` | Text – căn cứ chốt (số biên nhận, ghi chú xác nhận) |
| Model mới | `erp.crm.stage.history` | `lead_id`, `from_stage_id`, `to_stage_id`, `action` (`move`/`won`/`lost`/`reopen`), `user_id`, `date`, `reason`, `version_before`, `version_after` |
| Phương thức | `action_erp_move_stage(stage_id, expected_version, reason)` | Kiểm tra version, điều kiện giai đoạn, ghi lịch sử |
| Wizard | `erp.crm.stage.move.wizard`, `erp.crm.reopen.wizard` | Chuyển giai đoạn có lý do (wizard ghi nhận `erp_version` lúc mở để phát hiện xung đột); mở lại cơ hội có lý do |
| Giao diện | Kanban không cho kéo thả | Kế thừa `crm.crm_case_kanban_view_leads`, đặt `records_draggable="0"`; thanh trạng thái trên form không cho bấm trực tiếp → mọi lần đổi giai đoạn đi qua wizard hoặc nút Thắng/Mất native |
| Ghi đè | `write` (khi đổi `stage_id`), `action_set_won`, `action_set_lost`, `action_restore` | Ghi lịch sử + tăng `erp_version` mọi đường đổi giai đoạn; thắng bắt buộc `erp_won_evidence`; mất bắt buộc `lost_reason_id`; mở lại bắt buộc lý do |
| File | `models/mf03_crm_lead.py`, `models/mf03_crm_stage.py`, `models/mf03_stage_history.py`, `wizard/mf03_stage_wizards.py`, `views/mf03_*.xml`, `data/mf03_stage_data.xml`, `security/mf03/ir.model.access.csv`, `security/mf03_rules.xml`, `demo/mf03_demo.xml`, `tests/test_mf03_pipeline.py` |

#### MF-04 – Hoạt động chăm sóc · **Phan Ngọc Gia Ngân**

| Thành phần | Tên | Kiểu / mô tả |
|---|---|---|
| Dữ liệu `mail.activity.type` | 3 loại | Gọi tư vấn, Hẹn học thử, Nhắc đóng học phí (`res_model = 'crm.lead'`) |
| Field `mail.activity.type` | `erp_require_result` | Boolean – loại hoạt động bắt buộc ghi kết quả |
| Field `mail.activity` | `erp_reminder_key` | Char + `models.Constraint("UNIQUE(erp_reminder_key)")` – chống cron tạo nhắc trùng |
| Ghi đè | `mail.activity._action_done(feedback=False, attachment_ids=None)` | Chặn đánh dấu xong nếu loại hoạt động bắt buộc mà không có kết quả |
| Model mới | `erp.crm.care.note` | Ghi chú riêng của đội: `lead_id`, `team_id` (related `lead_id.team_id`, store), `user_id`, `note`, `is_private` + record rule theo đội |
| Field `crm.lead` | `erp_care_note_ids` | One2many `erp.crm.care.note` – tab "Ghi chú chăm sóc" trên form |
| Phương thức | `crm.lead._cron_erp_overdue_reminder(today=None)` | Hàm cron, nhận ngày để test được |
| Wizard | `erp.crm.activity.reassign.wizard` | Chuyển người phụ trách hoạt động khi nghỉ, bắt buộc lý do, ghi chatter |
| Cron | `mf04_cron_overdue_reminder` | Hằng ngày tạo nhắc cho lead quá hạn liên hệ, khóa `"remind:<lead_id>:<yyyy-mm-dd>"` |
| Cảnh báo | Xung đột lịch | Khi hẹn học thử trùng giờ với `calendar.event` khác của cùng người → cảnh báo, gợi ý giờ khác |
| File | `models/mf04_mail_activity.py`, `models/mf04_care_note.py`, `wizard/mf04_reassign_wizard.py`, `views/mf04_*.xml`, `data/mf04_activity_type_data.xml`, `data/mf04_cron.xml`, `security/mf04/ir.model.access.csv`, `security/mf04_rules.xml`, `demo/mf04_demo.xml`, `tests/test_mf04_activity.py` |

#### MF-05 – Bàn giao báo giá và hợp nhất hồ sơ · **Đinh Duy Phúc**

| Thành phần | Tên | Kiểu / mô tả |
|---|---|---|
| Field `crm.lead` | `erp_course_product_id` | Many2one `product.product` – khóa học sẽ báo giá |
| Field `crm.lead` | `erp_handoff_state` | Selection: `none`, `pending`, `done`, `error` |
| Field `crm.lead` | `erp_handoff_error` | Text |
| Field `sale.order` | `erp_handoff_key` | Char + `models.Constraint("UNIQUE(erp_handoff_key)")` |
| Phương thức | `action_erp_handoff_quotation()` | Kiểm tra dữ liệu → nếu đã có báo giá cùng khóa thì mở lại báo giá cũ → nếu chưa thì tạo `sale.order` có `opportunity_id` |
| Wizard | `erp.crm.merge.preview.wizard` | Xem trước khác biệt các lead, chọn giá trị giữ lại, chặn gộp khi ≥ 2 hồ sơ có báo giá đang mở (trừ Quản lý), sau đó gọi gộp native |
| Model tạm | `erp.crm.merge.preview.line` | Dòng so sánh từng field: `wizard_id`, `field_name`, `field_label`, `values_text`, `chosen_lead_id` |
| Action | `mf05_action_merge_preview` | `ir.actions.act_window` mở wizard, gắn vào menu Hành động của danh sách lead; AI-02 gọi action này với `active_ids` |
| Model mới | `erp.crm.merge.log` | `result_lead_id`, `merged_lead_names`, `user_id`, `date`, `snapshot_before` (Json) |
| Dữ liệu demo | Khóa học | 5 sản phẩm khóa học (IELTS 6.5, TOEIC 650, Giao tiếp cơ bản, Tin học văn phòng, Python cơ bản) |
| File | `models/mf05_crm_lead.py`, `models/mf05_sale_order.py`, `models/mf05_merge_log.py`, `wizard/mf05_merge_preview_wizard.py`, `views/mf05_*.xml`, `security/mf05/ir.model.access.csv`, `demo/mf05_demo.xml`, `tests/test_mf05_handoff_merge.py` |

#### MF-06 / MF-07 – AI · **Trần Minh Quân**

| Thành phần | Tên | Kiểu / mô tả |
|---|---|---|
| Model mới | `erp.crm.ai.proposal` | `lead_id`, `task` (`ai01_score`/`ai02_dedup`), `state` (`requested`, `queued`, `running`, `proposed`, `abstained`, `failed`, `accepted`, `rejected`, `expired`), `idempotency_key` (UNIQUE), `input_snapshot` (Json), `snapshot_hash`, `model_version`, `output` (Json), `confidence`, `requested_by`, `reviewer_id`, `decision_reason`, `error_message`, `attempt_count` |
| Field `crm.lead` | `erp_ai_score`, `erp_ai_score_date`, `erp_ai_model_version` | Chỉ ghi khi người dùng **chấp nhận** đề xuất AI-01 |
| Field `crm.lead` (đầu vào AI-01) | `erp_ai_lead_origin`, `erp_ai_do_not_email`, `erp_ai_do_not_call`, `erp_web_visits`, `erp_web_time_seconds`, `erp_web_pages_per_visit`, `erp_ai_occupation`, `erp_ai_main_need`, `erp_ai_specialization`, `erp_ai_free_material`, `erp_ai_ad_channels` | Ánh xạ từ feature của dataset X Education (xem `docs/ai/experiment_protocol.md` mục 1.3) |
| Cron | `ai_cron_process_proposals` | Mỗi phút lấy đề xuất `queued`, kiểm tra lại quyền + snapshot, gọi dịch vụ AI nội bộ (không theo redirect), có timeout, tối đa 3 lần thử, đo thời gian chờ và thời gian suy luận |
| Tham số | `erp_crm_student.ai_endpoint`, `erp_crm_student.ai_allowed_hosts`, `erp_crm_student.ai_timeout_seconds` | Mặc định `http://ai:8000`, `ai`, `10` |
| Dịch vụ | `ai/service` (FastAPI) | `POST /v1/ai01/score`, `POST /v1/ai02/candidates`, `GET /health` |
| File | `models/ai_proposal.py`, `models/ai_crm_lead.py`, `views/ai_*.xml`, `data/ai_params.xml`, `data/ai_cron.xml`, `security/ai/ir.model.access.csv`, `security/ai_rules.xml`, `tests/test_ai_proposal.py`, toàn bộ thư mục `ai/` |

### 4.3 Dữ liệu demo dùng chung (Phạm Nhật Huy, file `demo/common_demo.xml`)

File này nạp **đầu tiên** trong danh sách `demo` của manifest. Người khác tham chiếu bằng XML ID dưới đây (ví dụ `ref="common_team_english"`), không tự tạo lại.

| XML ID | Model | Nội dung |
|---|---|---|
| `common_user_tv_a`, `common_user_tv_b` | `res.users` | Tư vấn viên đội Tiếng Anh (nhóm Own Documents) |
| `common_user_tv_c` | `res.users` | Tư vấn viên đội Tin học |
| `common_user_cs_a` | `res.users` | Nhân viên chăm sóc đội Tiếng Anh |
| `common_user_ql` | `res.users` | Quản lý kinh doanh |
| `common_team_english`, `common_team_it` | `crm.team` | Đội Tiếng Anh, Đội Tin học |
| `common_source_facebook`, `common_source_website`, `common_source_seminar`, `common_source_referral` | `utm.source` | Nguồn lead |
| `common_lead_01` … `common_lead_30` | `crm.lead` | 30 lead tên Việt giả lập, đủ các nguồn/khóa học, có vài cặp nghi trùng |

### 4.4 File dùng chung và cách sửa

| File | Ai được sửa | Cách sửa |
|---|---|---|
| `__manifest__.py` | Tất cả | Chỉ thêm dòng trong khối tên mình |
| `models/__init__.py`, `wizard/__init__.py`, `tests/__init__.py` | Tất cả | Chỉ thêm dòng `from . import ...` trong khối tên mình |
| `security/groups.xml` | Bảo (Leader tạo sẵn bản đầu ở Tuần 1) | Người khác cần nhóm mới thì nhắn Bảo |
| `docs/SRS.md` | Tất cả | Chỉ sửa mục của luồng mình; mục chung do Quân sửa |
| `docs/architecture.md` (file này) | Quân | Muốn đổi thiết kế thì đề xuất trong group |
| `compose.yaml`, `config/*`, `README.md` | Quân | |

---

## 5. Luồng xử lý AI (MF-06, MF-07)

```
Người dùng bấm "AI: chấm điểm" trên lead
  │
  ▼
Odoo kiểm tra quyền → chụp snapshot các field đầu vào → tính snapshot_hash
  │
  ▼
Tạo erp.crm.ai.proposal (requested → kiểm quyền/schema → queued, idempotency_key = task:lead_id:snapshot_hash)
  │   (bấm lại khi dữ liệu chưa đổi → UNIQUE chặn, trả về đề xuất cũ)
  ▼
Cron mỗi phút: queued → running → gọi http://ai:8000 (chỉ host trong allowlist, timeout 10 s)
  │        ├─ lỗi/timeout → failed (attempt_count + 1, thử lại tối đa 3 lần)
  │        └─ OK → proposed hoặc abstained (không đủ căn cứ)
  ▼
Người dùng xem đề xuất (điểm, độ tin cậy, yếu tố chính / ứng viên trùng, trường khớp)
  │
  ├─ Từ chối (bắt buộc lý do) → rejected
  └─ Chấp nhận → kiểm tra lại quyền + snapshot_hash hiện tại
          ├─ dữ liệu lead đã đổi → expired, yêu cầu chạy lại
          └─ khớp → accepted:
                AI-01: ghi erp_ai_score (KHÔNG đổi giai đoạn, KHÔNG đóng lead)
                AI-02: mở wizard xem trước gộp của MF-05 (người dùng tự xác nhận gộp)
```

---

## 6. Phân quyền (tóm tắt, chi tiết ở `docs/security-matrix.md`)

| Vai trò nghiệp vụ | Nhóm Odoo | Phạm vi |
|---|---|---|
| Nhân viên kinh doanh (tư vấn viên) | `sales_team.group_sale_salesman` (native) | Lead/cơ hội được giao cho mình |
| Quản lý kinh doanh | `sales_team.group_sale_manager` (native) | Toàn bộ, phân công, duyệt ngoại lệ, gộp hồ sơ có báo giá |
| Nhân viên chăm sóc | `erp_crm_student.group_crm_care` (mới, Bảo tạo) | Ghi hoạt động, lịch hẹn, ghi chú chăm sóc của đội mình |

Lưu ý Odoo 19: nhóm quyền dùng field `privilege_id` (model `res.groups.privilege`), **không** dùng `category_id` trực tiếp như tài liệu cũ.

---

## 7. Môi trường và triển khai

Xem `docs/deployment-guide.md`. Tóm tắt lệnh: `docker compose up -d`, mở `http://localhost:8069`, database `odoo_lab`, Apps → Update Apps List → cài "ERP CRM Student - Nhóm A".
