# Báo cáo kiểm thử

**Người tổng hợp:** Phan Ngọc Gia Ngân · **Phiên bản:** 0.1 (khung Tuần 2) · **Điền:** Tuần 6–7 · **Kế hoạch:** `docs/test-plan.md`

## 1. Môi trường

| Mục | Giá trị |
|---|---|
| Odoo / PostgreSQL | `odoo:19.0` / `postgres:15` (Docker) |
| Database | `odoo_lab` (thủ công), `odoo_test` (tự động), database sạch khi hồi quy |
| Commit kiểm thử | (mã commit trên `main`) |
| Ngày chạy | |

## 2. Kết quả theo luồng (test case thủ công)

| Luồng | Người viết | Người chạy chéo | Tổng ca | Đạt | Không đạt | Bug Jira | Tỷ lệ đạt |
|---|---|---|---|---|---|---|---|
| MF-01 Tiếp nhận và phân công lead | Bảo | Phúc | | | | | |
| MF-02 Đánh giá lead và tạo cơ hội | Huy | Bảo | | | | | |
| MF-03 Pipeline và giai đoạn cơ hội | Linh | Huy | | | | | |
| MF-04 Hoạt động chăm sóc | Ngân | Linh | | | | | |
| MF-05 Bàn giao báo giá và hợp nhất hồ sơ | Phúc | Ngân | | | | | |
| MF-06 AI-01 Chấm xác suất chuyển đổi | Quân | Quân | 30 | | | | |
| MF-07 AI-02 Phát hiện trùng | Quân | Quân | 30 | | | | |
| **Tổng** | | | | | | | |

Tiêu chí đạt (test-plan mục 6): ≥ 90% test case thủ công đạt; ca không đạt phải có bug Jira và lý do.

## 3. Test tự động

| Lần chạy | Lệnh | Số test | Lỗi | Ảnh dòng kết quả |
|---|---|---|---|---|
| Hồi quy Tuần 7 | `odoo -d <db_sach> -i erp_crm_student --test-enable --test-tags /erp_crm_student --stop-after-init` | | | |

Kết quả yêu cầu: `0 failed, 0 error(s)`.

## 4. Tiêu chí chấp nhận

| AC | Nội dung | Test case chứng minh | Đạt? |
|---|---|---|---|
| CRM-AC-01 | Nhập lại cùng định danh nguồn không tạo lead trùng | MF-01 | |
| CRM-AC-02 | Chuyển lead lặp lại không tạo nhiều khách hàng/cơ hội | TC-MF02-c11 | |
| CRM-AC-03 | Lịch sử cho biết ai, khi nào, căn cứ nào | TC-MF03-c10 | |
| CRM-AC-04 | Không hoàn thành chỉ vì đến lịch nhắc | TC-MF04-c10 | |
| CRM-AC-05 | Gửi lại bàn giao không tạo báo giá/khách trùng | MF-05 | |
| CRM-AC-06 | AI-01 đạt 10 RQ, 30 ca tích hợp | `docs/ai/integration_cases_ai01.md` | |
| CRM-AC-07 | AI-02 đạt 10 RQ, 30 ca tích hợp | `docs/ai/integration_cases_ai02.md` | |

## 5. Bug

| Mã Jira | Luồng | Mô tả | Mức độ (Cao/Trung bình/Thấp) | Người sửa | Trạng thái |
|---|---|---|---|---|---|
| | | | | | |

## 6. Kết luận

(Tuần 7: số ca đạt/tổng, bug còn tồn tại và ảnh hưởng, đề xuất)
