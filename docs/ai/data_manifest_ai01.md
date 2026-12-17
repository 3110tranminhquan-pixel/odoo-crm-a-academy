# Manifest dữ liệu AI-01 (DATA-01)

**Người phụ trách:** Trần Minh Quân · Điền ở Tuần 1–2, cập nhật khi dữ liệu thay đổi.

| Mục | Giá trị |
|---|---|
| Tên dataset | X Education – Leads.csv |
| Nguồn / URL tải | (Tuần 1 điền URL trang Kaggle đã tải) |
| Chủ sở hữu / người đăng | (Tuần 1 điền) |
| Giấy phép | (Tuần 1 điền đúng như trang Kaggle ghi; nếu "Unknown" thì ghi rõ và chỉ dùng cho mục đích học tập, không phân phối lại) |
| Ngày tải | |
| Đơn vị mẫu | 1 lead |
| Số dòng × cột gốc | 9.240 × 37 (kiểm tra lại khi tải) |
| SHA-256 file gốc | (lệnh: `Get-FileHash Leads.csv -Algorithm SHA256` hoặc `sha256sum Leads.csv`) |
| Vị trí lưu | `ai/ai01_lead_scoring/data/raw/Leads.csv` (đã bị `.gitignore` chặn, **không commit**) |
| Target | `Converted` |
| Tỷ lệ nhãn | (Tuần 1 điền: số 0 / số 1) |
| Thời gian thu thập | Không có cột thời gian → dùng `Lead Number` làm thứ tự (G0-A2) |
| Cột bị loại | Xem `experiment_protocol.md` mục 1.2 |
| Số dòng sau làm sạch | |
| Dòng bị loại và lý do | |
| Split | Train / Val / Test theo `Lead Number`: số dòng mỗi tập, SHA-256 của `split_ids.json` |
| PII | Không có tên/email/SĐT thật trong dataset |
| Ánh xạ sang Odoo | `experiment_protocol.md` mục 1.3 |
