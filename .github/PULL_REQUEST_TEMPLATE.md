## Thông tin

- **Mã Jira:** CNPMNA-
- **Hạng mục / Luồng / Sprint:** (ví dụ DESIGN / MF-01 / Sprint 2)
- **Người làm:**
- **Đã gửi group và được chốt:** Có / Chưa được chốt (ghi lý do)

## Đã làm gì

-
-

## File thay đổi chính

-

## Truy vết yêu cầu

- FR / MF / RQ / AC liên quan:
- Phần dùng native Odoo:
- Phần custom mới:

## Bằng chứng kiểm tra

- [ ] Cài mới / nâng cấp add-on không lỗi (ảnh log hoặc ảnh Apps)
- [ ] Test tự động: `... 0 failed, 0 error(s) of N tests` (nếu tuần có code)
- [ ] Test thủ công bằng user thường (không chỉ admin)
- [ ] Ảnh chụp màn hình trong `docs/images/MF-0X/`

## Checklist bắt buộc

- [ ] Đã đọc `CONTRIBUTING.md` và `docs/architecture.md` phần luồng của mình
- [ ] Chỉ sửa file của mình; file dùng chung chỉ thêm dòng trong khối tên mình
- [ ] Đúng tên field/model/file theo `docs/architecture.md`
- [ ] Cú pháp Odoo 19: `<list>`, không `attrs`/`states`, `models.Constraint`, `privilege_id`
- [ ] Không `sudo()` để né quyền, không `cr.commit()`, không SQL tay
- [ ] Không commit `.env`, `config/odoo.conf`, file `.db`, mật khẩu, dữ liệu cá nhân thật
- [ ] Mọi commit bắt đầu bằng mã `CNPMNA-`

## Chưa làm được / ghi chú cho Leader

-
