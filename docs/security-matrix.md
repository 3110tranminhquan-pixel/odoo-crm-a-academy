# Ma trận phân quyền

**Người phụ trách:** Mai Hoàng Bảo · **Phiên bản:** 0.1 (khung – Bảo hoàn thiện ở Tuần 2) · **Ngày:** 17/12/2026

## 1. Vai trò và nhóm Odoo

| Vai trò | Nhóm Odoo | Kế thừa (implied) | Ghi chú |
|---|---|---|---|
| Nhân viên kinh doanh | `sales_team.group_sale_salesman` | `base.group_user` | Native, chỉ thấy tài liệu của mình |
| Quản lý kinh doanh | `sales_team.group_sale_manager` | `sales_team.group_sale_salesman_all_leads` | Native |
| Nhân viên chăm sóc | `erp_crm_student.group_crm_care` | `sales_team.group_sale_salesman` | Mới, khai báo trong `security/groups.xml` với `privilege_id` riêng |

## 2. Ma trận quyền theo model (C = tạo, R = đọc, W = sửa, D = xóa)

| Model | Nhân viên KD | Nhân viên chăm sóc | Quản lý | Luồng |
|---|---|---|---|---|
| `crm.lead` (native) | CRW (của mình) | RW (đội mình) | CRWD | MF-01..05 |
| `erp.crm.assign.rule` | R | R | CRWD | MF-01 |
| `erp.crm.disqualify.wizard` | CRW | – | CRW | MF-02 |
| `erp.crm.stage.history` | R (lead mình) | R (đội mình) | R | MF-03 |
| `erp.crm.stage.move.wizard`, `erp.crm.reopen.wizard` | CRW | – | CRW | MF-03 |
| `erp.crm.care.note` | CRW (đội mình) | CRW (đội mình) | CRWD | MF-04 |
| `erp.crm.activity.reassign.wizard` | CRW | CRW | CRW | MF-04 |
| `erp.crm.merge.preview.wizard` | CRW | – | CRW | MF-05 |
| `erp.crm.merge.log` | R | – | R | MF-05 |
| `erp.crm.ai.proposal` | CR (lead mình), W khi duyệt | R | CRW | MF-06/07 |

Bảo hoàn thiện bảng này ở Tuần 2 sau khi các bạn chốt model ở `docs/flows/MF-0X.md`. Không ai có quyền D trên bảng lịch sử/log (chỉ đọc) để giữ vết.

## 3. Record rule

| Rule | Model | Domain | Nhóm | Luồng |
|---|---|---|---|---|
| Ghi chú theo đội | `erp.crm.care.note` | `['|', ('team_id', '=', False), ('team_id.member_ids', 'in', [user.id])]` (đối chiếu field thật ở 19.0) | Nhân viên KD, chăm sóc | MF-04 |
| Lịch sử theo lead được đọc | `erp.crm.stage.history` | theo quyền đọc lead | Nhân viên KD | MF-03 |
| Đề xuất AI theo lead | `erp.crm.ai.proposal` | `[('lead_id.user_id', '=', user.id)]` | Nhân viên KD | MF-06/07 |

## 4. Kiểm thử phân quyền bắt buộc

Theo `CUSTOMIZATION_GUIDE.md` mục 4: user thường, user khác đội, hai user cùng đội, user vừa bị gỡ nhóm; thử cả thao tác qua giao diện, export và gọi phương thức trực tiếp.
