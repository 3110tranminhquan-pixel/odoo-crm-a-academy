# Kế hoạch kiểm thử

**Người phụ trách:** Phan Ngọc Gia Ngân (tổng hợp) · mỗi người viết test cho luồng của mình · **Phiên bản:** 0.1 · **Ngày:** 17/12/2026

## 1. Mục tiêu

Chứng minh 7 luồng (MF-01 → MF-07) chạy đúng yêu cầu trong `docs/SRS.md`, đúng tiêu chí chấp nhận CRM-AC-01 → CRM-AC-07, đúng phân quyền và chống trùng.

## 2. Các mức kiểm thử

| Mức | Nội dung | Công cụ | Người làm | Tuần |
|---|---|---|---|---|
| Unit / tích hợp trong Odoo | Model, ràng buộc, quyền, chống trùng | `TransactionCase` (`tests/test_mf0X_*.py`) | Chủ luồng | 5 |
| Kiểm thử thủ công (UAT) | Chạy test case c01…c10 trên giao diện | Trình duyệt, `docs/test-cases/MF-0X.md` | Chủ luồng | 6 |
| Kiểm thử chéo | Người khác chạy lại test case của mình | `docs/test-cases/MF-0X.md` | Theo bảng mục 5 | 6 |
| Tích hợp AI | 30 ca mỗi chức năng AI | `docs/ai/integration_cases_ai0X.md` | Quân | 6 |
| Hồi quy | Chạy toàn bộ test tự động trên database sạch | Lệnh mục 6.2 trong `CONTRIBUTING.md` | Ngân + Quân | 7 |
| Nghiệm thu | Demo end-to-end 7 luồng từ clone sạch | Kịch bản demo | Cả nhóm | 8 |

## 3. Môi trường

- Docker: `odoo:19.0`, `postgres:15`; database `odoo_test` (test tự động), `odoo_lab` (thủ công), `odoo_demo` (demo).
- User kiểm thử (tạo trong database, mật khẩu không ghi lên Git):

| Login | Nhóm quyền | Đội | Dùng để |
|---|---|---|---|
| `tv_a` | Nhân viên kinh doanh (Own Documents) | Đội Tiếng Anh | User thường A |
| `tv_b` | Nhân viên kinh doanh (Own Documents) | Đội Tiếng Anh | User thường B cùng đội |
| `tv_c` | Nhân viên kinh doanh (Own Documents) | Đội Tin học | User khác đội |
| `cs_a` | Nhân viên chăm sóc | Đội Tiếng Anh | Chăm sóc |
| `ql` | Quản lý kinh doanh | Tất cả | Quản lý |

## 4. Quy ước test case

- Mã: `TC-MF0X-cNN` (ví dụ `TC-MF01-c03`).
- Mỗi test case có: Mã, Mục đích, Tiền điều kiện, Input (dữ liệu cụ thể), Các bước, Kết quả mong đợi (Output), Kết quả thực tế, Đạt/Không đạt, Ảnh minh chứng, Người test, Ngày.
- Mỗi luồng tối thiểu **10 test case**, gồm: ≥ 3 đường chính, ≥ 3 ngoại lệ, ≥ 2 phân quyền, ≥ 1 chống trùng/idempotency, ≥ 1 ca theo RQ-CORE.

## 5. Phân công kiểm thử chéo (Tuần 6)

| Người kiểm | Kiểm luồng của |
|---|---|
| Mai Hoàng Bảo | MF-02 (Huy) |
| Phạm Nhật Huy | MF-03 (Linh) |
| Nguyễn Tấn Linh | MF-04 (Ngân) |
| Phan Ngọc Gia Ngân | MF-05 (Phúc) |
| Đinh Duy Phúc | MF-01 (Bảo) |
| Trần Minh Quân | MF-06, MF-07 + xác nhận lại cả 5 luồng khi merge |

## 6. Tiêu chí đạt

- 100% test tự động pass (`0 failed, 0 error(s)`).
- ≥ 90% test case thủ công đạt; ca không đạt phải có bug trên Jira và lý do.
- Tất cả tiêu chí CRM-AC-01 → 07 đạt.

## 7. Báo cáo kiểm thử

Ngân tổng hợp vào `docs/test-report.md` ở Tuần 7: số test case, đạt/không đạt theo luồng, bug còn tồn tại, ảnh dòng kết quả test tự động.
