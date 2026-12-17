# 30 ca kiểm thử tích hợp – AI-01 Chấm xác suất chuyển đổi lead (SYS-05)

**Người phụ trách:** Trần Minh Quân · Viết dữ liệu test ở Tuần 5, chạy ở Tuần 6 trên Odoo + service `ai` thật (không mock).

Đủ các nhóm SYS-05: happy path, thiếu dữ liệu, OOD/cold-start, mâu thuẫn, score thấp/abstain, không có quyền, nguồn đổi version, retry trùng, lỗi model, người dùng từ chối, cộng 2 ca LOCAL.

| Mã | Nhóm | Tình huống / input | Kết quả mong đợi | Kết quả thực tế | Đạt? | Ảnh / log |
|---|---|---|---|---|---|---|
| IT-AI01-01 | Happy path | Lead đủ dữ liệu, tương tác cao, nguồn Reference | proposed, P(won) cao, có 3 yếu tố chính | | | |
| IT-AI01-02 | Happy path | Lead đủ dữ liệu, tương tác thấp, nguồn Olark Chat | proposed, P(won) thấp | | | |
| IT-AI01-03 | Happy path | Chấp nhận đề xuất | accepted; erp_ai_score được ghi; giai đoạn KHÔNG đổi | | | |
| IT-AI01-04 | Happy path | Từ chối đề xuất có lý do | rejected; lý do lưu; điểm trên lead không đổi | | | |
| IT-AI01-05 | Happy path | Quản lý xem đề xuất của lead người khác | Xem được theo quyền quản lý | | | |
| IT-AI01-06 | Thiếu dữ liệu | Lead thiếu > 30% feature | abstained, kèm danh sách trường thiếu | | | |
| IT-AI01-07 | Thiếu dữ liệu | Lead không có số liệu website (cold-start, ca khó 'lead mới không lịch sử') | proposed có cảnh báo hoặc abstained theo ngưỡng | | | |
| IT-AI01-08 | OOD / cold-start | Nguồn lead chưa từng có trong train (ca khó 'đổi nguồn chiến dịch') | Xử lý như 'khác', có cảnh báo OOD | | | |
| IT-AI01-09 | OOD / cold-start | Giá trị số bất thường (visits = 500) | Không lỗi; cảnh báo giá trị ngoài phân bố | | | |
| IT-AI01-10 | Mâu thuẫn | Do Not Call = có nhưng đã có hoạt động gọi | Đề xuất vẫn chạy, hiển thị cảnh báo mâu thuẫn | | | |
| IT-AI01-11 | Score thấp / abstain | Độ tin cậy < 0,6 | abstained, không ghi điểm | | | |
| IT-AI01-12 | Ca khó 'cùng khách nhiều cơ hội' | Cùng khách có 2 cơ hội, chấm từng cơ hội | Hai đề xuất độc lập, gắn đúng lead | | | |
| IT-AI01-13 | Ca khó 'ít won' | Lead thuộc slice tỷ lệ chuyển đổi thấp | Điểm thấp, đã hiệu chỉnh; hiển thị độ tin cậy | | | |
| IT-AI01-14 | Không có quyền | User A bấm chấm lead của user B (khác đội) | AccessError, không tạo đề xuất | | | |
| IT-AI01-15 | Không có quyền | User A gọi RPC đọc đề xuất của lead user B | AccessError | | | |
| IT-AI01-16 | Không có quyền | User bị gỡ nhóm Sales khi đề xuất đang queued | Cron kiểm tra lại quyền → failed/expired, không trả kết quả | | | |
| IT-AI01-17 | Không có quyền | Nhân viên chăm sóc bấm Chấp nhận | Bị chặn theo ma trận quyền | | | |
| IT-AI01-18 | Nguồn đổi version | Sửa lead sau khi có đề xuất rồi bấm Chấp nhận | expired, yêu cầu chạy lại | | | |
| IT-AI01-19 | Nguồn đổi version | Sửa lead khi đề xuất đang running | Kết quả về bị đánh dấu expired | | | |
| IT-AI01-20 | Nguồn đổi version | Lead bị lưu trữ (archive) trước khi chấp nhận | Không cho chấp nhận | | | |
| IT-AI01-21 | Retry trùng | Bấm 'AI: chấm điểm' 2 lần liên tiếp khi dữ liệu không đổi | Chỉ 1 đề xuất (UNIQUE idempotency_key) | | | |
| IT-AI01-22 | Retry trùng | Hai user cùng chấp nhận 1 đề xuất | Một accepted, người còn lại nhận thông báo đã xử lý | | | |
| IT-AI01-23 | Retry trùng | Cron chạy 2 lần trên cùng đề xuất | Không gọi model 2 lần, không ghi 2 lần | | | |
| IT-AI01-24 | Lỗi model | Tắt service ai rồi bấm chấm | failed sau 3 lần thử, có thông báo; MF-02/03 vẫn dùng bình thường | | | |
| IT-AI01-25 | Lỗi model | Service trả JSON sai schema | failed, lỗi validate, không ghi gì vào lead | | | |
| IT-AI01-26 | Lỗi model | Timeout (service chậm > 10 s) | failed timeout, thử lại không tạo bản trùng | | | |
| IT-AI01-27 | Lỗi model | Khởi động lại container web khi đề xuất đang running | Cron lần sau xử lý tiếp, không mất, không trùng | | | |
| IT-AI01-28 | Người dùng từ chối | Từ chối không nhập lý do | Bị chặn, bắt buộc lý do | | | |
| IT-AI01-29 | LOCAL | Đổi ai_endpoint thành https://api.openai.com | Bị chặn trước khi gửi (ngoài allowlist) | | | |
| IT-AI01-30 | LOCAL | Từ container ai thử truy cập Internet | Thất bại (mạng internal) | | | |

**Tổng kết:** … / 30 đạt.
