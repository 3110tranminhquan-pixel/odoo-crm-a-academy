# Ma trận phân quyền

**Người phụ trách:** Mai Hoàng Bảo · **Phiên bản:** 0.2 (Tuần 2 – tổng hợp từ mục 8 của MF-01 → MF-05) · **Ngày:** 28/12/2026

## 1. Vai trò và nhóm Odoo

| Vai trò | Nhóm Odoo | Kế thừa (implied) | Ghi chú |
|---|---|---|---|
| Nhân viên kinh doanh | `sales_team.group_sale_salesman` | `base.group_user` | Native, chỉ thấy lead của mình và lead chưa giao |
| Quản lý kinh doanh | `sales_team.group_sale_manager` | `sales_team.group_sale_salesman_all_leads` | Native, thấy toàn bộ |
| Nhân viên chăm sóc | `erp_crm_student.group_crm_care` | `sales_team.group_sale_salesman` | Mới, khai báo trong `security/groups.xml` với `privilege_id` riêng |

Nhân viên chăm sóc kế thừa Nhân viên kinh doanh nên có mọi quyền của nhóm đó. Cột "Nhân viên chăm sóc" ở mục 2 ghi quyền thực tế sau khi kế thừa.

## 2. Ma trận quyền theo model (C = tạo, R = đọc, W = sửa, D = xóa)

| Model | Nhân viên KD | Nhân viên chăm sóc | Quản lý | Luồng |
|---|---|---|---|---|
| `crm.lead` (native) | CRW (của mình) | CRW (của mình), RW (đội mình) | CRWD | MF-01..05 |
| `crm.stage` (native) | R | R | CRWD | MF-03 |
| `crm.lost.reason` (native) | R | R | CRWD | MF-02, MF-03 |
| `mail.activity` (native) | Theo quyền trên lead | Theo quyền trên lead | Theo quyền trên lead | MF-01, MF-04 |
| `mail.activity.type` (native) | R | R | CRWD | MF-04 |
| `sale.order` (native) | CRW (của mình) | CRW (của mình) | CRWD | MF-05 |
| `erp.crm.assign.rule` | R | R | CRWD | MF-01 |
| `erp.crm.disqualify.wizard` | CRW | CRW | CRW | MF-02 |
| `erp.crm.stage.history` | CR (lead mình) | CR (lead mình, đội mình) | CR | MF-03 |
| `erp.crm.stage.move.wizard`, `erp.crm.reopen.wizard` | CRW | CRW | CRW | MF-03 |
| `erp.crm.care.note` | CRW (sửa ghi chú của mình) | CRW (sửa ghi chú của mình) | CRWD | MF-04 |
| `erp.crm.activity.reassign.wizard` | CRW | CRW | CRW | MF-04 |
| `erp.crm.merge.preview.wizard`, `erp.crm.merge.preview.line` | CRW | CRW | CRW | MF-05 |
| `erp.crm.merge.log` | CR (của mình) | CR (của mình) | CR | MF-05 |
| `erp.crm.ai.proposal` | CRW (lead mình) | CRW (lead mình) | CRW | MF-06/07 |
| `erp.crm.ai.decision.wizard` | CRW | CRW | CRW | MF-06/07 |

- Lịch sử giai đoạn và log gộp có quyền **C** vì dòng log được ghi bằng quyền của chính người thao tác. Không ai có W hoặc D trên hai bảng này, để giữ vết.
- Wizard là bảng tạm nhưng Odoo 19 vẫn cần khai báo quyền, thiếu thì mở lên bị lỗi quyền.
- Model mới khai báo trong `security/<luồng>/ir.model.access.csv` của từng người. Model native giữ quyền sẵn có của Odoo.

## 3. Record rule

| Rule | Model | Quyền áp dụng | Domain | Nhóm | Luồng |
|---|---|---|---|---|---|
| "Personal Leads" (native) | `crm.lead` | tất cả | `['\|', ('user_id', '=', user.id), ('user_id', '=', False)]` | Nhân viên KD | MF-01..05 |
| "All Leads" (native) | `crm.lead` | tất cả | `[(1, '=', 1)]` | Quản lý | MF-01..05 |
| `mf04_rule_lead_care_team` | `crm.lead` | đọc, sửa | `[('team_id.member_ids', 'in', [user.id])]` | Nhân viên chăm sóc | MF-04 |
| "Personal Orders" (native) | `sale.order` | tất cả | `['\|', ('user_id', '=', user.id), ('user_id', '=', False)]` | Nhân viên KD | MF-05 |
| "All Orders" (native) | `sale.order` | tất cả | `[(1, '=', 1)]` | Quản lý | MF-05 |
| `mf03_rule_history_salesman` | `erp.crm.stage.history` | tất cả | `[('lead_id.user_id', 'in', [user.id, False])]` | Nhân viên KD | MF-03 |
| `mf03_rule_history_care` | `erp.crm.stage.history` | tất cả | `[('lead_id.team_id.member_ids', 'in', [user.id])]` | Nhân viên chăm sóc | MF-03 |
| `mf03_rule_history_manager` | `erp.crm.stage.history` | tất cả | `[(1, '=', 1)]` | Quản lý | MF-03 |
| `mf04_rule_care_note_read` | `erp.crm.care.note` | đọc | `['\|', ('is_private', '=', False), ('team_id.member_ids', 'in', [user.id])]` | Nhân viên KD | MF-04 |
| `mf04_rule_care_note_write` | `erp.crm.care.note` | sửa, tạo | `[('user_id', '=', user.id)]` | Nhân viên KD | MF-04 |
| `mf04_rule_care_note_manager` | `erp.crm.care.note` | tất cả | `[(1, '=', 1)]` | Quản lý | MF-04 |
| Log gộp của mình | `erp.crm.merge.log` | tất cả | `['\|', ('user_id', '=', user.id), ('result_lead_id.user_id', '=', user.id)]` | Nhân viên KD | MF-05 |
| Log gộp cho quản lý | `erp.crm.merge.log` | tất cả | `[(1, '=', 1)]` | Quản lý | MF-05 |
| Đề xuất AI theo lead | `erp.crm.ai.proposal` | tất cả | `[('lead_id.user_id', 'in', [user.id, False])]` | Nhân viên KD | MF-06/07 |
| Đề xuất AI cho quản lý | `erp.crm.ai.proposal` | tất cả | `[(1, '=', 1)]` | Quản lý | MF-06/07 |

- Các rule gắn nhóm được cộng dồn (OR): người thuộc hai nhóm thấy được phần của cả hai. Vì vậy Nhân viên chăm sóc thấy lead của mình **và** lead của đội.
- "Quyền áp dụng: tất cả" chỉ lọc bản ghi, vẫn phải có quyền tương ứng ở mục 2.
- Quản lý cũng kế thừa nhóm Nhân viên KD nên mỗi model có rule cho nhân viên đều phải có thêm rule `[(1, '=', 1)]` cho Quản lý.

## 4. Kiểm thử phân quyền bắt buộc

Theo `CUSTOMIZATION_GUIDE.md` mục 4: user thường, user khác đội, hai user cùng đội, user vừa bị gỡ nhóm; thử cả thao tác qua giao diện, export và gọi phương thức trực tiếp.
