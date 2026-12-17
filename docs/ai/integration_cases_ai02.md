# 30 ca kiểm thử tích hợp – AI-02 Phát hiện lead/khách trùng (SYS-05)

**Người phụ trách:** Trần Minh Quân · Viết dữ liệu test ở Tuần 5, chạy ở Tuần 6 trên Odoo + service `ai` thật (không mock).

Đủ các nhóm SYS-05: happy path, thiếu dữ liệu, OOD/cold-start, mâu thuẫn, score thấp/abstain, không có quyền, nguồn đổi version, retry trùng, lỗi model, người dùng từ chối, cộng 2 ca LOCAL.

| Mã | Nhóm | Tình huống / input | Kết quả mong đợi | Kết quả thực tế | Đạt? | Ảnh / log |
|---|---|---|---|---|---|---|
| IT-AI02-01 | Happy path | Lead trùng có/không dấu: 'Nguyễn Văn An' và 'Nguyen Van An', cùng SĐT | proposed, ứng viên đúng ở top-1, trường khớp: tên, SĐT | | | |
| IT-AI02-02 | Happy path | Lead trùng gõ sai 1 ký tự email | Ứng viên đúng trong top-5 | | | |
| IT-AI02-03 | Happy path | Chấp nhận ứng viên → mở xem trước gộp MF-05 | accepted; wizard MF-05 mở với 2 lead; chưa gộp khi người dùng chưa xác nhận | | | |
| IT-AI02-04 | Happy path | Từ chối ứng viên có lý do | rejected; lý do lưu | | | |
| IT-AI02-05 | Happy path | Quản lý tìm trùng trên toàn bộ | Ứng viên từ mọi đội | | | |
| IT-AI02-06 | Thiếu dữ liệu | Lead chỉ có tên, không email/SĐT | abstained hoặc điểm thấp, cảnh báo thiếu định danh | | | |
| IT-AI02-07 | Thiếu dữ liệu | Lead không có tên, chỉ email | Vẫn tìm theo email chuẩn hóa | | | |
| IT-AI02-08 | OOD / cold-start | Database chỉ có 1 lead | Không có ứng viên, trả 'không có trùng' | | | |
| IT-AI02-09 | OOD / cold-start | Tên nước ngoài/ký tự đặc biệt | Không lỗi | | | |
| IT-AI02-10 | Mâu thuẫn | Cùng email (email gia đình) nhưng khác tên, khác ngày sinh (ca khó 'email dùng chung') | Không xếp là trùng chắc chắn; hiển thị khác biệt | | | |
| IT-AI02-11 | Score thấp / abstain | Top-1 dưới ngưỡng τ | abstained: 'không đủ căn cứ' | | | |
| IT-AI02-12 | Ca khó 'hai người cùng tên' | Hai 'Trần Thị Mai' khác SĐT, khác email | Không đề xuất gộp hoặc điểm thấp | | | |
| IT-AI02-13 | Ca khó 'đổi SĐT' | Cùng tên + email, SĐT khác | Ứng viên đúng trong top-5, ghi rõ SĐT khác | | | |
| IT-AI02-14 | Ca khó 'công ty con' | Hai người khác nhau cùng công ty | Không coi là trùng chỉ vì cùng công ty | | | |
| IT-AI02-15 | Ca khó kết hợp | Không dấu + đổi SĐT cùng lúc | Ứng viên đúng trong top-5 | | | |
| IT-AI02-16 | Không có quyền | User A tìm trùng: ứng viên thuộc lead của đội khác | Ứng viên ngoài phạm vi không hiện | | | |
| IT-AI02-17 | Không có quyền | User A gọi RPC xem đề xuất của user B | AccessError | | | |
| IT-AI02-18 | Không có quyền | Bị gỡ nhóm khi job đang chạy | failed/expired | | | |
| IT-AI02-19 | Nguồn đổi version | Sửa email lead rồi chấp nhận đề xuất cũ | expired | | | |
| IT-AI02-20 | Nguồn đổi version | Ứng viên bị lưu trữ/xóa trước khi chấp nhận | Không cho chấp nhận ứng viên đó | | | |
| IT-AI02-21 | Nguồn đổi version | Ứng viên đã bị gộp vào lead khác | Đề xuất expired | | | |
| IT-AI02-22 | Retry trùng | Bấm 'AI: tìm trùng' 2 lần, dữ liệu không đổi | Chỉ 1 đề xuất | | | |
| IT-AI02-23 | Retry trùng | Hai người cùng chấp nhận 1 đề xuất | Chỉ 1 lần mở gộp có hiệu lực | | | |
| IT-AI02-24 | Retry trùng | Cron xử lý lặp | Không gọi model 2 lần | | | |
| IT-AI02-25 | Lỗi model | Tắt service ai | failed, MF-05 gộp thủ công vẫn dùng được | | | |
| IT-AI02-26 | Lỗi model | Service trả ứng viên không tồn tại | Validate loại bỏ, không lỗi | | | |
| IT-AI02-27 | Lỗi model | Timeout | failed, thử lại không trùng | | | |
| IT-AI02-28 | Người dùng từ chối | Từ chối không nhập lý do | Bị chặn | | | |
| IT-AI02-29 | LOCAL | Đổi ai_endpoint sang domain ngoài | Bị chặn trước khi gửi | | | |
| IT-AI02-30 | LOCAL | Service ai theo redirect ra ngoài | Odoo không theo redirect (allow_redirects=False), báo lỗi | | | |

**Tổng kết:** … / 30 đạt.
