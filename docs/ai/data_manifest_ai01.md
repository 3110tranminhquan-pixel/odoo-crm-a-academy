# Manifest dữ liệu AI-01 (DATA-01)

**Người phụ trách:** Trần Minh Quân · Điền ở Tuần 1–2, cập nhật khi dữ liệu thay đổi.

| Mục | Giá trị |
|---|---|
| Tên dataset | X Education – Leads.csv |
| Nguồn / URL tải | https://www.kaggle.com/datasets/amolbhone/lead-score-case-study (bộ "Lead Score - Upgrad Case study about X Education", Version 3). Chỉ tải 2 file `Leads.csv` và `Leads Data Dictionary.xlsx` |
| Chủ sở hữu / người đăng | Người đăng trên Kaggle: AMOL BHONE (cập nhật 16/09/2022). Dữ liệu gốc từ case study Lead Scoring của UpGrad (công ty giả định X Education) |
| Giấy phép | Trang Kaggle ghi **CC0: Public Domain**. Vì dữ liệu gốc thuộc case study UpGrad và người đăng lại tự gắn nhãn CC0, nhóm chỉ dùng cho mục đích học tập, **không phân phối lại** dữ liệu (không đưa lên GitHub) |
| Ngày tải | 17/12/2026 |
| Đơn vị mẫu | 1 lead |
| Số dòng × cột gốc | 9.240 × 37 (đã kiểm tra khi tải, tên cột khớp mô tả trong protocol) |
| SHA-256 file gốc | `1426dffd94246b8c7f08d1080d9c04115a0c4b67eadcba1ed9d2fa10d3762802` (2.368.803 byte; Kaggle trả về dạng zip, đã giải nén ra `Leads.csv`) |
| Vị trí lưu | `ai/ai01_lead_scoring/data/raw/Leads.csv` (đã bị `.gitignore` chặn, **không commit**) |
| Target | `Converted` |
| Tỷ lệ nhãn | 0: 5.679 · 1: 3.561 (38,54% chuyển đổi) |
| Thời gian thu thập | Không có cột thời gian → dùng `Lead Number` làm thứ tự (G0-A2) |
| Cột bị loại | Xem `experiment_protocol.md` mục 1.2. Đã loại 13 cột: Tags, Last Activity, Last Notable Activity, Lead Quality, Lead Profile, 4 cột Asymmetrique (rò rỉ nhãn hoặc do nhân viên điền sau khi chăm sóc); Prospect ID (mã định danh); Country, City (không dùng); How did you hear about X Education (thiếu 80%) |
| Số dòng sau làm sạch | 9.240 |
| Dòng bị loại và lý do | 0 dòng. Giá trị `Select` được coi là thiếu; thiếu được giữ làm một mức riêng, không xóa dòng |
| Split | Train / Val / Test theo `Lead Number` (70/15/15): train 6.468 dòng (2.454 dương, 37,9%) · val 1.386 (618 dương, 44,6%) · test 1.386 (489 dương, 35,3%). Kèm 3 rolling fold. SHA-256 của `split_ids.json`: `8a0474738a078deb14fea5a9e5e2f629f3b996924dde8857499e7d4d579db5d6` (chạy lại `prepare.py` ra cùng giá trị) |
| PII | Không có tên/email/SĐT thật trong dataset |
| Ánh xạ sang Odoo | `experiment_protocol.md` mục 1.3 |
| Môi trường chạy | Python 3.11.18 · pandas 2.2.3 · numpy 2.1.3 · scikit-learn 1.6.1 · matplotlib 3.9.2 (theo `ai/requirements.txt`) |
| EDA (chỉ dùng tập train, trừ hình 1) | `ai/ai01_lead_scoring/eda.py` → 3 hình bên dưới |

## Nhận xét EDA

**Hình 1. Tỷ lệ chuyển đổi theo 10 khoảng `Lead Number`** (dùng toàn bộ nhãn, chỉ để kiểm tra giả định chia theo thời gian):

![Tỷ lệ chuyển đổi theo Lead Number](img/ai01_conversion_by_lead_number.png)

Tỷ lệ dao động 32,7% – 45,8% (chênh 13,1 điểm %): 4 khoảng đầu 34–37%, khoảng 5–8 lên 39–46%, khoảng cuối giảm còn 32,7%. Dữ liệu có trôi theo thời gian, nên tập val (44,6%) và test (35,3%) có tỷ lệ nhãn khác train (37,9%). Đã ghi vào G0-A2 (18/12): giữ chia theo `Lead Number`, calibration học bằng CV trong phần train thay vì trên val, báo ECE theo từng fold và theo lát cắt; ghi drift vào model card.

**Hình 2. Tỷ lệ thiếu theo cột (tập train, tính cả `Select`):**

![Tỷ lệ thiếu theo cột](img/ai01_missing.png)

Các cột thiếu nhiều nhất (How did you hear 80%, Lead Profile 73%, 4 cột Asymmetrique 63,7%, Lead Quality 51%) đều nằm trong danh sách bị loại. Trong các cột được giữ, Specialization thiếu 35,2%, What matters most 29,1%, current occupation 28,8% → giữ "thiếu" làm một mức riêng. Cột số thiếu khoảng 1%.

**Hình 3. Tỷ lệ chuyển đổi theo `Lead Source` (tập train, 10 nguồn nhiều lead nhất):**

![Tỷ lệ chuyển đổi theo Lead Source](img/ai01_target_by_source.png)

Welingak Website (98,9%, n=92) và Reference (89,3%, n=354) gần như luôn chuyển đổi; Google 40,5%, Organic Search 39,6%, Direct Traffic 32,0%, Olark Chat 24,3%. `Lead Source` là feature mạnh. Các nguồn rất ít lead (Click2call 3, bing 5, Press_Release 2) nên gộp thành "Khác" khi train (đề xuất, chốt ở Tuần 2 cùng protocol; trùng với slice "nguồn hiếm < 50 mẫu" ở protocol mục 1.6).
