# CNPM Nhóm A – CRM cho Trung tâm đào tạo A-Academy (Odoo 19)

**Môn:** Công nghệ phần mềm – Trường ĐH Giao thông vận tải TP.HCM
**Đề tài:** Tùy biến phân hệ CRM của Odoo 19 Community cho một trung tâm đào tạo (giả lập): tiếp nhận người đăng ký tư vấn, đánh giá, theo dõi pipeline, chăm sóc, bàn giao báo giá học phí, cùng hai chức năng AI do nhóm tự huấn luyện (chấm xác suất chuyển đổi và phát hiện hồ sơ trùng).

---

## Bắt đầu nhanh (Windows PowerShell)

Yêu cầu: Docker Desktop (WSL 2), Git.

```powershell
cd $HOME\Documents
git clone https://github.com/3110tranminhquan-pixel/odoo-crm-a-academy.git
cd odoo-crm-a-academy
copy .env.example .env
copy config\odoo.conf.example config\odoo.conf
# mở 2 file vừa copy, đổi các chỗ CHANGE_ME thành mật khẩu của bạn
docker compose up -d
```

Mở `http://localhost:8069` → tạo database `odoo_lab` (Language **English (US)**, không tick Demo data) → Apps: cài **CRM**, **Sales** → **Update Apps List** → cài **ERP CRM Student - Nhóm A**.

Hướng dẫn đầy đủ: [`CONTRIBUTING.md`](CONTRIBUTING.md) mục 2 · Triển khai, test, backup: [`docs/deployment-guide.md`](docs/deployment-guide.md)

---

## Thành viên và phân công

| Thành viên | Vai trò | Luồng | Tài liệu luồng |
|---|---|---|---|
| Trần Minh Quân | Leader, tích hợp, AI | MF-06, MF-07 | [`MF-06.md`](docs/flows/MF-06.md), [`MF-07.md`](docs/flows/MF-07.md) |
| Mai Hoàng Bảo | Thành viên | MF-01 Tiếp nhận và phân công lead | [`MF-01.md`](docs/flows/MF-01.md) |
| Phạm Nhật Huy | Thành viên | MF-02 Đánh giá lead và tạo cơ hội | [`MF-02.md`](docs/flows/MF-02.md) |
| Nguyễn Tấn Linh | Thành viên | MF-03 Pipeline và giai đoạn | [`MF-03.md`](docs/flows/MF-03.md) |
| Phan Ngọc Gia Ngân | Thành viên | MF-04 Hoạt động chăm sóc | [`MF-04.md`](docs/flows/MF-04.md) |
| Đinh Duy Phúc | Thành viên | MF-05 Bàn giao báo giá và hợp nhất | [`MF-05.md`](docs/flows/MF-05.md) |

Sprint 1 tuần, bắt đầu thứ Tư, hạn nộp 23:59 Chủ nhật. Lịch 8 sprint: [`CONTRIBUTING.md`](CONTRIBUTING.md) mục 1.2.

---

## Tình trạng hiện tại

Cập nhật: 29/12/2026 (hết Tuần 2)

| Luồng | Phân tích | Thiết kế | Code | Test | Ghi chú |
|---|:---:|:---:|:---:|:---:|---|
| MF-01 Tiếp nhận và phân công lead | ✅ | ✅ | ⬜ | ⬜ | Code từ Tuần 3 |
| MF-02 Đánh giá lead và tạo cơ hội | ✅ | ✅ | ⬜ | ⬜ | Code từ Tuần 3 |
| MF-03 Pipeline và giai đoạn | ✅ | ✅ | ⬜ | ⬜ | Code từ Tuần 3 |
| MF-04 Hoạt động chăm sóc | ✅ | ✅ | ⬜ | ⬜ | Code từ Tuần 3 |
| MF-05 Bàn giao báo giá và hợp nhất | ✅ | ✅ | ⬜ | ⬜ | Code từ Tuần 3 |
| MF-06 AI-01 Chấm xác suất chuyển đổi | ⚠️ | ⬜ | 🟨 | ⬜ | Đã kiểm tra dữ liệu, chạy 2 baseline, khóa protocol |
| MF-07 AI-02 Phát hiện trùng | ⚠️ | ⬜ | 🟨 | ⬜ | Đã tạo dữ liệu cặp, khóa protocol |

⬜ chưa làm · 🟨 đang làm · ✅ xong · ⚠️ xong một phần (Leader cập nhật mỗi thứ Ba)

---

## Công nghệ

| Thành phần | Công nghệ |
|---|---|
| ERP | Odoo 19.0 Community (Docker image `odoo:19.0`) |
| CSDL | PostgreSQL 15 |
| Add-on | `custom_addons/erp_crm_student` (Python, XML) – kế thừa `crm.lead`, phụ thuộc `crm`, `sale_crm` |
| AI | Python, scikit-learn, FastAPI – tự huấn luyện, chạy nội bộ, không gọi API bên thứ ba |
| Quản lý | Jira (Scrum, sprint 1 tuần, key `CNPMNA`), GitHub (fork + Pull Request) |

---

## Tài liệu

| Tài liệu | Nội dung |
|---|---|
| [`docs/project-plan.md`](docs/project-plan.md) | Kế hoạch quản lý dự án: phạm vi, giờ làm dự kiến, rủi ro, phân công |
| [`docs/SRS.md`](docs/SRS.md) | Đặc tả yêu cầu phần mềm |
| [`docs/architecture.md`](docs/architecture.md) | Kiến trúc, thiết kế field/model, người phụ trách từng file |
| [`docs/G0_decisions.md`](docs/G0_decisions.md) | Các quyết định cần chốt trước khi code/train |
| [`docs/security-matrix.md`](docs/security-matrix.md) | Ma trận phân quyền |
| [`docs/test-plan.md`](docs/test-plan.md) | Kế hoạch kiểm thử |
| [`docs/flows/`](docs/flows) | Phân tích và thiết kế từng luồng MF-01 → MF-07 |
| [`docs/test-cases/`](docs/test-cases) | Test case thủ công |
| [`docs/ai/`](docs/ai) | Protocol thực nghiệm, manifest dữ liệu, model card, 30 ca tích hợp, bằng chứng chạy nội bộ |
| **Báo cáo tuần** | [Tuần 1](docs/reports/weekly/W01.md) · [Tuần 2](docs/reports/weekly/W02.md) |
| [`docs/deployment-guide.md`](docs/deployment-guide.md) | Hướng dẫn triển khai |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Quy tắc nhóm, Git, code Odoo 19 |

---

## Lưu ý

- Dữ liệu trong hệ thống là **dữ liệu giả lập**; không chứa thông tin cá nhân thật.
- Repo không chứa mật khẩu: `.env` và `config/odoo.conf` do mỗi người tự tạo từ file mẫu.
