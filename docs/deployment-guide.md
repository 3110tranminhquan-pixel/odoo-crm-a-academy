# Hướng dẫn triển khai

**Người phụ trách:** Đinh Duy Phúc (hoàn thiện ở Tuần 7) · **Phiên bản:** 0.1 · **Ngày:** 17/12/2026

## 1. Yêu cầu máy

| Thành phần | Tối thiểu |
|---|---|
| Hệ điều hành | Windows 10/11 có WSL 2, hoặc macOS |
| RAM | 8 GB (Docker dùng khoảng 4 GB) |
| Ổ trống | 15 GB |
| Phần mềm | Docker Desktop, Git, trình duyệt Chrome/Edge |

## 2. Cài lần đầu

Làm theo `CONTRIBUTING.md` mục 2 (cài phần mềm, clone, tạo `.env` và `config/odoo.conf`, `docker compose up -d`, tạo database `odoo_lab`, cài CRM + Sales, bật Leads, cài `ERP CRM Student`).

## 3. Kiểm tra sau khi cài

```powershell
docker compose ps
```
- `db`: running (healthy); `web`: running.
- Mở `http://localhost:8069` → đăng nhập → menu CRM có các mục của nhóm.

## 4. Nâng cấp add-on sau khi kéo code mới

```powershell
git pull
docker compose stop web
docker compose run --rm web odoo -d odoo_lab -u erp_crm_student --stop-after-init
docker compose start web
```

## 5. Chạy test tự động

```powershell
docker compose stop web
docker compose run --rm web odoo -d odoo_test -i erp_crm_student --test-enable --test-tags /erp_crm_student --stop-after-init
docker compose start web
```
Lần sau thay `-i` bằng `-u`.

## 6. Database demo

```powershell
docker compose stop web
docker compose run --rm web odoo -d odoo_demo -i erp_crm_student --with-demo --stop-after-init
docker compose start web
```

## 7. Dịch vụ AI (từ Tuần 4)

Leader bổ sung mục này khi thêm service `ai` vào `compose.yaml`: cách build, kiểm tra `GET /health`, kiểm tra không có Internet.

## 8. Sao lưu và khôi phục

1. Mở `http://localhost:8069/web/database/manager`.
2. **Backup** database, nhập master password, chọn **zip (includes filestore)**, lưu vào thư mục `backups/` (đã bị `.gitignore` chặn).
3. **Restore** sang tên khác (ví dụ `odoo_restore_test`) để kiểm tra; không ghi đè database đang dùng.

## 9. Gỡ lỗi

Xem `CONTRIBUTING.md` mục 9 và log: `docker compose logs --tail 100 web`.
