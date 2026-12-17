# Bằng chứng AI chạy nội bộ (LOCAL-01..03)

**Người phụ trách:** Trần Minh Quân · Điền ở Tuần 6–7.

## 1. Danh sách endpoint thực

| Service | Chủ vận hành | Image / checksum | Địa chỉ | Mạng |
|---|---|---|---|---|
| ai (FastAPI) | Nhóm A | (sha256 của image) | `http://ai:8000` | `ai_internal` (internal: true) |
| web (Odoo) | Nhóm A | `odoo:19.0` | – | default + ai_internal |

## 2. Cấu hình chặn mạng

(dán đoạn `networks` trong `compose.yaml`, tham số `erp_crm_student.ai_allowed_hosts`)

## 3. Kịch bản kiểm tra

| # | Kịch bản | Lệnh / thao tác | Kết quả mong đợi | Kết quả thực tế | Ảnh |
|---|---|---|---|---|---|
| 1 | Container ai không ra được Internet | `docker compose exec ai python -c "import urllib.request; urllib.request.urlopen('https://example.com', timeout=5)"` | Lỗi kết nối | | |
| 2 | Container ai không phân giải DNS ngoài | `docker compose exec ai python -c "import socket; socket.gethostbyname('example.com')"` | Lỗi | | |
| 3 | Odoo từ chối endpoint ngoài allowlist | Đổi `ai_endpoint` = `https://api.openai.com` rồi bấm chấm điểm | Bị chặn trước khi gửi | | |
| 4 | Odoo từ chối IP ngoài | `ai_endpoint` = `http://8.8.8.8` | Bị chặn | | |
| 5 | Không theo redirect | Service trả 302 ra ngoài | Odoo báo lỗi, không theo | | |
| 6 | Model chạy khi không có Internet | Tắt Wi-Fi, chạy chấm điểm và tìm trùng | Chạy bình thường | | |
| 7 | Timeout / lỗi không fallback ra ngoài | Tắt service ai | failed, không gọi đâu khác | | |
| 8 | Log không chứa dữ liệu nhạy cảm | Xem log web và ai | Không có email/SĐT đầy đủ | | |

## 4. Kiểm tra phụ thuộc

`pip freeze` của image ai; không có thư viện gọi API bên thứ ba (openai, anthropic, google-generativeai...).
