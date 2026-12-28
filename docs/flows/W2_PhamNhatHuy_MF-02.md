# MF-02 – Đánh giá lead và tạo cơ hội

| Mục | Nội dung |
|---|---|
| Người phụ trách | Phạm Nhật Huy |
| Yêu cầu | CRM-FR-02 · Tiêu chí chấp nhận CRM-AC-02 · CRM-RQ-CORE-02 |
| Phiên bản | 0.3 (Tuần 2 – đặc tả chi tiết, sơ đồ, thiết kế dữ liệu & demo) |
| Cập nhật lần cuối | 27/12/2026 |

> Các mục ghi "(Tuần X điền)" là phần người phụ trách phải viết đúng tuần đó. Không xóa tiêu đề mục. Tên field/model/file phải khớp `docs/architecture.md` mục 4.2.

---

## 1. Yêu cầu từ đề bài (giữ nguyên, không sửa)

- **Tác nhân chính:** Nhân viên kinh doanh
- **Kích hoạt:** Đã có đủ thông tin nhu cầu của người đăng ký
- **Tiền điều kiện:** Lead thuộc quyền xử lý của người dùng
- **Hậu điều kiện:** Lead chuyển trạng thái và cơ hội có nguồn rõ ràng
- **Yêu cầu bổ sung (CRM-RQ-CORE-02):** Input: lead snapshot, nhu cầu, tiêu chí qualification và thông tin còn thiếu. Logic: không coi AI score là quyền chuyển trạng thái; giữ lý do quyết định con người. Nghiệm thu bổ sung: lead score cao nhưng thiếu trường bắt buộc không tự qualified; lead chưa đủ cửa sổ không bị coi lost.
- **Tiêu chí chấp nhận CRM-AC-02:** Chuyển lead lặp lại không tạo nhiều khách hàng hay cơ hội ngoài ý muốn.

## 2. Tác nhân và quyền trong luồng

| Tác nhân | Vai trò trong luồng | Quyền và giới hạn |
|---|---|---|
| Nhân viên kinh doanh (Salesperson) | Tiếp nhận, cập nhật thông tin, đánh giá và chuyển lead thành cơ hội | Chỉ xử lý lead thuộc phạm vi được phân quyền (người phụ trách/đội); được ghi nhu cầu, ngày muốn học, mức phù hợp; được qualified khi đủ điều kiện; khi loại phải ghi lý do. Không được xem dữ liệu liên hệ ngoài phạm vi quyền. |
| Quản lý kinh doanh (Sales Manager) | Theo dõi kết quả đánh giá, hỗ trợ xử lý trường hợp cần can thiệp | Có quyền quản lý theo nhóm quyền Odoo được cấp; xem và xử lý lead theo phạm vi quản lý. Không được bỏ qua kiểm tra nghiệp vụ hoặc tự động gộp hồ sơ chỉ vì trùng tên. |
| Hệ thống Odoo CRM | Lưu lead, kiểm tra quyền, hỗ trợ chuyển đổi và liên kết khách hàng | Thực thi kiểm tra ở server; ghi nhận người thực hiện/thời điểm đối với thao tác đánh giá; ngăn hiệu ứng phụ khi yêu cầu chuyển đổi bị gửi lặp. |

**Nguyên tắc phân quyền:**
- Người dùng phải có quyền truy cập bản ghi lead trước khi xem hoặc cập nhật dữ liệu.
- Không dùng `sudo()` để vượt qua quyền truy cập. Kiểm tra quyền phải được thực hiện ở server, không chỉ ẩn nút trên giao diện.
- Thông tin liên hệ chỉ hiển thị theo quyền sở hữu hoặc đội được phân công.
- AI score (nếu có) chỉ hỗ trợ ưu tiên chăm sóc, không phải căn cứ tự động chuyển `erp_qualification_state` sang `qualified` hoặc `disqualified`.

## 3. Luồng chính: Input → Các bước → Output (Tuần 2 chi tiết hóa)

Dữ liệu dưới đây là dữ liệu giả dùng để mô tả thao tác kiểm thử, không phải thông tin khách hàng thật.

| Bước | Người thực hiện | Input cụ thể (tên field thật) | Xử lý | Output mong đợi (field/trạng thái thay đổi) | Thông báo lỗi (tiếng Việt) |
|---|---|---|---|---|---|
| 1. Mở lead và lịch sử trao đổi | Nhân viên kinh doanh | `id`, `name`, `contact_name="Nguyễn Minh Anh"`, `email_from="minhanh.nguyen@example.com"`, `phone="0900000123"`, `source_id` (Facebook A-Academy), `team_id` (Tiếng Anh), `message_ids` | Mở lead được phân công, kiểm tra thông tin liên hệ, nguồn, ghi chú và lịch sử trao đổi trên chatter. | Hiển thị đúng lead cần đánh giá; `erp_qualification_state` đang là `'pending'`. | *"Bạn không có quyền truy cập hồ sơ lead này."* (nếu vi phạm record rule Personal Leads). |
| 2. Ghi nhu cầu, thời điểm và mức phù hợp | Nhân viên kinh doanh | `contact_name="Nguyễn Minh Anh"`, `erp_need_note="Luyện IELTS đạt 6.5, học tối 2-4-6"`, `erp_expected_start="2027-01-15"`, `erp_fit_level="high"` | Lưu các trường đánh giá vào `crm.lead`. Nếu chưa thu thập đủ thông tin thì giữ `'pending'`, không tự loại lead. | Lưu thành công 3 trường đánh giá; `erp_qualification_state` vẫn giữ `'pending'`. | Nếu bấm Đủ điều kiện khi thiếu trường trong `erp_crm_student.qualify_required_fields`: *"Lead chưa đủ điều kiện, còn thiếu: [danh sách]."* (MSG-05; danh sách gồm các trường trong `erp_crm_student.qualify_required_fields` còn trống và "email hoặc số điện thoại" nếu thiếu cả hai) |
| 3. Xác minh khách hàng mới hay đã có | Nhân viên kinh doanh; Odoo hỗ trợ | `email_from="minhanh.nguyen@example.com"`, `phone="0900000123"` (dùng `email_normalized`, `phone_sanitized`) | Đối chiếu khách hàng hiện hữu qua `_find_matching_partner()` (theo email); nếu không thấy thì tìm tiếp `res.partner` có cùng SĐT chuẩn hóa (BR-01). Có thì liên kết qua `_handle_partner_assignment(force_partner_id=partner.id)`, chưa có thì tạo mới qua `_handle_partner_assignment(create_missing=True)`. Không gộp chỉ vì trùng tên. | Xác định rõ: liên kết `partner_id` hiện hữu hoặc tạo mới 1 `res.partner`. | *"Không đủ quyền tạo hoặc liên kết khách hàng."* (nếu thiếu quyền trên `res.partner`). |
| 4. Quyết định đủ điều kiện hoặc ghi lý do loại | Nhân viên kinh doanh | **Đủ điều kiện:** bấm `action_erp_qualify()`.<br>**Loại:** mở `erp.crm.disqualify.wizard`, nhập `reason="Khách không còn nhu cầu học trong quý này"` (lý do mất cố định là "Không phù hợp", người dùng không chọn) | Đối chiếu checklist (không bỏ qua dù `erp_ai_score` cao). Nếu `erp_fit_level == 'low'` thì chặn nút Đủ điều kiện. Nếu loại, bắt buộc nhập `reason` không rỗng/không toàn khoảng trắng và gọi `action_set_lost(lost_reason_id=<"Không phù hợp">)` – lý do lấy từ dữ liệu MF-03 `erp_crm_student.mf03_lost_reason_not_fit` (G0-B8). | **Đủ điều kiện:** cho phép sang bước 5.<br>**Loại:** Lead chuyển Lost (`active=False`, `lost_reason_id` = Không phù hợp), `erp_qualification_state = 'disqualified'`, `erp_disqualify_reason = reason`, ghi `message_post` lý do. | - Nếu `erp_fit_level == 'low'`: *"Mức độ phù hợp thấp, vui lòng sử dụng nút 'Không phù hợp' để loại lead."*<br>- Nếu loại nhưng `reason` rỗng: *"Vui lòng nhập lý do loại lead."* (MSG-06) |
| 5. Tạo cơ hội liên kết nếu được chấp nhận | Nhân viên kinh doanh; Odoo CRM | `lead.partner_id`, gọi `lead.convert_opportunity(lead.partner_id)` | Nếu `type == 'opportunity'` rồi thì không làm gì thêm (chống chuyển lặp). Nếu chưa, gọi hàm native `convert_opportunity`. | `type` đổi thành `'opportunity'`, `erp_qualification_state = 'qualified'`, `erp_qualified_by = env.user`, `erp_qualified_date = now`, ghi `message_post` *"Đủ điều kiện – người đánh giá …"*. | Nếu bấm lặp khi đã là cơ hội: không tạo khách/cơ hội mới, báo *"Lead này đã được chuyển thành cơ hội [tên cơ hội]. Không tạo thêm cơ hội mới."* (MSG-07) và mở chính cơ hội hiện có. |

### 3.1 Quy tắc đủ điều kiện theo G0

Lead chỉ được đánh giá `qualified` khi đồng thời đáp ứng:
1. Có email (`email_from`) **hoặc** số điện thoại (`phone`) – G0-B7.
2. Có nhu cầu học (`erp_need_note`).
3. Có ngày dự kiến bắt đầu (`erp_expected_start`).
4. Mức phù hợp (`erp_fit_level`) không phải `low`.

Mục 2–4 đọc từ tham số `erp_crm_student.qualify_required_fields`; mục 1 kiểm tra riêng trong code vì là điều kiện "hoặc". Điểm AI cao không thay thế checklist này và không trao quyền tự chuyển trạng thái cho AI. Khi thiếu một trong các điều kiện, lead ở trạng thái `pending`; nhân viên cần bổ sung dữ liệu hoặc tiếp tục chăm sóc.

### 3.2 Dữ liệu và dấu vết cần lưu

| Dữ liệu | Ý nghĩa |
|---|---|
| `erp_qualification_state` | Trạng thái đánh giá: `pending` (mặc định), `qualified`, `disqualified`. |
| `erp_need_note` | Nội dung nhu cầu học của khách. |
| `erp_expected_start` | Ngày khách dự kiến bắt đầu học. |
| `erp_fit_level` | Mức phù hợp do nhân viên đánh giá: `low`, `medium`, `high`. |
| `erp_disqualify_reason` | Lý do loại lead, bắt buộc khi chuyển sang trạng thái bị loại. |
| `erp_qualified_by` | Người thực hiện đánh giá đủ điều kiện. |
| `erp_qualified_date` | Thời điểm đánh giá đủ điều kiện. |

`erp_qualified_by` và `erp_qualified_date` là thông tin hệ thống, chỉ đọc và không sao chép khi duplicate lead theo thiết kế bắt buộc.

## 4. Nhánh thay thế và ngoại lệ

Ngoài hai nhánh bắt buộc trong đề bài, MF-02 cần xử lý các trường hợp sau:

| Mã | Tình huống | Cách xử lý mong đợi | Kết quả |
|---|---|---|---|
| ALT-01 | Chưa đủ dữ liệu nhu cầu hoặc chưa có ngày muốn học | Không chuyển sang `qualified`; giữ `pending`; hiển thị/ghi rõ trường còn thiếu để nhân viên bổ sung. | Lead không bị loại nhầm và chưa tạo cơ hội. |
| ALT-02 | Khách đã có hồ sơ trong hệ thống | Cho nhân viên chọn liên kết hồ sơ hiện hữu; kiểm tra email/SĐT; không tạo khách hàng mới nếu đã xác định đúng hồ sơ. | Lead/cơ hội liên kết với đúng khách hàng hiện hữu. |
| ALT-03 | Nghi trùng do trùng tên nhưng email và SĐT khác | Không tự gộp hoặc tự liên kết; yêu cầu nhân viên xác minh thêm. | Hai người khác nhau vẫn được giữ thành hai hồ sơ. |
| ALT-04 | Hai nhân viên cùng gửi thao tác chuyển một lead gần như đồng thời | Server khóa dòng lead (`SELECT ... FOR UPDATE`) rồi mới kiểm tra lại `type`; yêu cầu đến sau thấy lead đã là cơ hội thì dừng. Nếu yêu cầu thứ hai không còn hợp lệ, trả thông báo và không tạo thêm bản ghi. | Không phát sinh khách hàng/cơ hội trùng; dữ liệu nhất quán. |
| ALT-05 | Người dùng không có quyền mở hoặc sửa lead | Từ chối thao tác ở server; không tiết lộ dữ liệu liên hệ của lead ngoài phạm vi. | Không thay đổi trạng thái hay dữ liệu. |
| ALT-06 | Nhân viên đánh giá nhầm và muốn sửa quyết định loại | Mở lại bằng wizard "Mở lại" của MF-03 (bắt buộc lý do, ghi lịch sử). MF-02 kế thừa `action_restore`: sau khi mở lại, lead `disqualified` trở về `pending`; giữ `erp_disqualify_reason` để truy vết. | Có thể khôi phục quy trình nhưng vẫn truy vết được quyết định trước đó. |

**Ngoại lệ theo đề bài cần giữ nguyên:**
- Chưa đủ dữ liệu: giữ trạng thái chờ đánh giá (`pending`).
- Khách đã có: liên kết hồ sơ hiện hữu, không tạo khách mới.

## 5. Sơ đồ (Tuần 2 vẽ)

### 5.1 Use case

```plantuml
@startuml
left to right direction
actor "Nhân viên kinh doanh" as NV
actor "Quản lý kinh doanh" as QL

rectangle "Phân hệ MF-02: Đánh giá lead & Tạo cơ hội (A-Academy)" {
  usecase "Xem lead và lịch sử trao đổi" as UC1
  usecase "Cập nhật nhu cầu, thời điểm & mức phù hợp" as UC2
  usecase "Đánh giá Đủ điều kiện\n(action_erp_qualify)" as UC3
  usecase "Xác minh / liên kết khách hàng\n(native _find_matching_partner)" as UC4
  usecase "Chuyển lead thành cơ hội\n(native convert_opportunity)" as UC5
  usecase "Loại lead không phù hợp\n(erp.crm.disqualify.wizard)" as UC6
  usecase "Theo dõi lịch sử đánh giá\n(người làm, thời điểm, lý do)" as UC7
}

NV --> UC1
NV --> UC2
NV --> UC3
NV --> UC6
UC3 ..> UC4 : <<include>>
UC3 ..> UC5 : <<include>>
QL --> UC1
QL --> UC7
QL --> UC3
QL --> UC6
@enduml
```

![Use case MF-02](../images/MF-02/w2-usecase.png)

### 5.2 Activity diagram

```plantuml
@startuml
start
:Nhân viên KD mở lead;
if (Có quyền truy cập lead? [ALT-05]) then (Không)
  :Chặn AccessError (Personal Leads);
  stop
else (Có)
endif

if (Lead đã là Opportunity? [ALT-04]) then (Có)
  :Không tạo mới khách/cơ hội;\nMở lại chính Opportunity đó;
  stop
else (Chưa - đang là Lead)
endif

:Nhập erp_need_note, erp_expected_start,\nerp_fit_level, contact_name;

if (Quyết định của nhân viên?) then (Đủ điều kiện)
  :Đọc tham số\nerp_crm_student.qualify_required_fields;
  if (Đủ trường bắt buộc và có email hoặc SĐT?\n(Không bỏ qua dù AI score cao) [ALT-01]) then (Thiếu)
    :Giữ trạng thái pending;\nBáo UserError liệt kê trường thiếu;
    stop
  else (Đủ)
  endif

  if (erp_fit_level == 'low'?) then (Có)
    :Báo UserError gợi ý dùng\nnút "Không phù hợp";
    stop
  else (Không - medium/high)
  endif

  :Khóa dòng lead, kiểm tra lại type [ALT-04];
  :Tìm khách theo email (_find_matching_partner),\nkhông thấy thì theo SĐT chuẩn hóa [ALT-02];
  if (Có khách cùng email hoặc SĐT?) then (Có)
    :_handle_partner_assignment(force_partner_id);
  else (Chưa)
    if (Chỉ trùng tên với khách khác? [ALT-03]) then (Có)
      :Không tự liên kết;\nnhân viên tự xác minh;
    else (Không)
    endif
    :_handle_partner_assignment(create_missing=True);
  endif

  :Gọi convert_opportunity(lead.partner_id);
  :Ghi erp_qualification_state = 'qualified',\nerp_qualified_by, erp_qualified_date;
  :Ghi message_post lịch sử đánh giá;
  stop

else (Không phù hợp)
  :Mở erp.crm.disqualify.wizard;
  :Nhập reason\n(lý do mất cố định "Không phù hợp");
  if (reason rỗng hoặc toàn khoảng trắng?) then (Có)
    :Báo UserError yêu cầu nhập lý do;
    stop
  else (Không)
  endif
  :Gọi action_set_lost(lost_reason_id = Không phù hợp);
  :Ghi erp_qualification_state = 'disqualified',\nerp_disqualify_reason = reason;
  :Ghi message_post kèm lý do loại;
  if (Sau này mở lại qua wizard MF-03? [ALT-06]) then (Có)
    :Bắt buộc lý do mở lại;\nerp_qualification_state = 'pending';
  else (Không)
  endif
  stop
endif
@enduml
```

![Activity MF-02](../images/MF-02/w2-activity.png)

### 5.3 Sơ đồ chuyển trạng thái (nếu luồng có trạng thái riêng)

```plantuml
@startuml
[*] --> pending : Tạo mới lead
pending --> pending : Thiếu dữ liệu (ALT-01)\nhoặc AI score cao nhưng chưa qua checklist
pending --> qualified : Đủ điều kiện & chuyển đổi thành Opportunity\n(action_erp_qualify)
pending --> disqualified : Loại kèm lý do qua wizard\n(action_confirm)
disqualified --> pending : Mở lại / Restore có quyền [ALT-06]
qualified --> [*]
@enduml
```

![Chuyển trạng thái MF-02](../images/MF-02/w2-state.png)

## 6. Phân tích native và custom – fit-gap

Bảng dưới đây phân biệt khả năng chuẩn của Odoo CRM với phần cần tùy biến theo yêu cầu MF-02. Cột minh chứng dẫn tới ảnh chụp thật trên `odoo_lab` của Huy; dòng nào không có ảnh thì ghi căn cứ khác (mã nguồn Odoo 19, ảnh của luồng khác).

| STT | Năng lực cần có | Odoo 19 native | Đánh giá | Gap cần xử lý trong MF-02 | Minh chứng |
|---|---|---|---|---|---|
| 1 | Tạo và quản lý lead | CRM hỗ trợ tạo, xem và cập nhật lead. | Có | Cấu hình Leads và kiểm tra quyền theo đội/người phụ trách cho đúng dữ liệu demo A-Academy. | [ảnh](../images/MF-02/w1-03-tao-lead.png) |
| 2 | Ghi lịch sử trao đổi | Chatter hỗ trợ ghi nhận trao đổi và hoạt động trên bản ghi. | Một phần | Cần bảo đảm dấu vết đánh giá qualification gồm người thực hiện và thời điểm; chatter đơn thuần chưa thay thế trạng thái đánh giá có cấu trúc. | [ảnh](../images/MF-02/w1-03-tao-lead.png) |
| 3 | Ghi nhu cầu học | Có các trường CRM tổng quát như tên, liên hệ, mô tả/ghi chú. | Một phần | Bổ sung `erp_need_note` để lưu nhu cầu học theo cấu trúc riêng. | Ảnh form lead sau khi bật Developer Mode nếu có |
| 4 | Ghi ngày dự kiến bắt đầu học | Không có field nghiệp vụ MF-02 được quy định sẵn. | Không | Bổ sung `erp_expected_start`. | Ảnh form lead sau khi triển khai field ở tuần sau |
| 5 | Đánh giá mức phù hợp và trạng thái qualification | Odoo có thể quản lý stage/priority nhưng không đồng nghĩa checklist qualification riêng của nhóm. | Không | Bổ sung `erp_fit_level` và `erp_qualification_state` với mặc định `pending`. | Ảnh form lead/field sau khi triển khai |
| 6 | Chặn qualified khi thiếu điều kiện | Chuyển đổi lead native không tự áp dụng đầy đủ quy tắc G0-B7 của A-Academy. | Không | Tùy biến kiểm tra bốn điều kiện trước khi qualified; thông báo rõ trường còn thiếu. | Ảnh thử lead thiếu dữ liệu và thông báo sau khi triển khai |
| 7 | Chọn tạo mới/liên kết/không liên kết khách khi Convert | Wizard Convert to Opportunity có các lựa chọn khách hàng tương ứng. | Có | Cần kiểm thử cách xử lý email/SĐT đã tồn tại và bảo đảm lựa chọn liên kết đúng. | [ảnh](../images/MF-02/w1-04-convert-wizard.png) |
| 8 | Nhận diện khách hàng đã tồn tại | Odoo có cơ chế hỗ trợ tìm/chọn khách hàng khi chuyển đổi; hành vi gợi ý cần xác nhận bằng thử nghiệm. | Một phần | Bổ sung/kiểm tra quy tắc định danh email/SĐT đã chuẩn hóa; không gộp chỉ vì trùng tên. | [ảnh](../images/MF-02/w1-05-trung-email.png): Convert gợi ý "Merge with existing opportunities" vì 2 cơ hội cùng email an.nguyen@example.com |
| 9 | Chống tạo khách hàng/cơ hội khi bấm chuyển lặp | Convert native có quy trình chuyển lead, nhưng tiêu chí CRM-AC-02 yêu cầu kiểm soát rõ thao tác gửi lặp. | Một phần | Tùy biến `action_erp_qualify()` gọi cơ chế native và kiểm tra trạng thái trước khi tạo hiệu ứng; không tạo thêm khách/cơ hội ngoài ý muốn. | Theo mã nguồn Odoo 19, `convert_opportunity()` không kiểm tra `type`: gọi lại trên cơ hội đã chuyển vẫn ghi đè khách hàng và `date_conversion`. Kiểm thử bấm lặp: TC-MF02-c11 (Tuần 6). Ảnh cơ hội đã tạo: [w1-06](../images/MF-02/w1-06-co-hoi-da-tao.png) |
| 10 | Loại lead có lý do | CRM hỗ trợ Lost và Lost Reasons. | Một phần | Bắt buộc nhập lý do theo quy tắc MF-02; lưu nội dung cụ thể vào `erp_disqualify_reason` và dùng Lost reason native “Không phù hợp”. | [ảnh](../images/MF-02/w1-07-lost-lead.png) |
| 11 | Mở lại lead đã Lost | Có thể tìm lead Lost/đã lưu trữ và Restore theo quyền phù hợp. | Một phần | Cần bảo đảm khi mở lại có lý do, giữ kết quả cũ và lịch sử theo quy tắc chung CRM. | [ảnh](../images/MF-02/w1-07-lost-lead.png) (nút Restore); kết quả sau Restore: [ảnh thử của MF-03](../images/MF-03/w1-06-restore.png) |
| 12 | Lưu người và thời điểm đánh giá đủ điều kiện | Chatter có thể lưu hoạt động nhưng không thay thế hai field nghiệp vụ cố định. | Không | Bổ sung `erp_qualified_by`, `erp_qualified_date`, readonly và không copy. | Ảnh form sau khi triển khai field |
| 13 | AI hỗ trợ chấm điểm nhưng không tự quyết định | Đây là quy tắc nghiệp vụ riêng, không thể mặc định suy ra từ tính năng CRM. | Không | Điểm AI chỉ hiển thị/tham khảo; quyền chuyển trạng thái vẫn thuộc nhân viên và phải qua checklist. | Kiểm tra ở giai đoạn tích hợp AI |

### 6.1 Kết luận Fit-Gap

Odoo CRM đã cung cấp nền tảng quản lý lead, chatter, chuyển lead thành cơ hội, lựa chọn liên kết khách hàng và cơ chế Lost Reason/Restore. Tuy nhiên, các chức năng này chưa đáp ứng đầy đủ quy trình đánh giá riêng của A-Academy. Phần cần tùy biến trọng tâm là bộ field qualification, checklist bắt buộc trước khi qualified, lưu người/thời điểm đánh giá, bắt buộc lý do loại và chống phát sinh khách hàng/cơ hội khi thao tác lặp.

Đã thử trên `odoo_lab` (21/12/2026): tạo 3 lead giả (Lê Hoàng Nam – Python, Trần Thị Bình – TOEIC 650, Nguyễn Văn An – IELTS), mở wizard Convert to Opportunity, thử 2 cơ hội trùng email, đánh dấu Lost. Convert lặp dựa trên mã nguồn Odoo 19 (`addons/crm/models/crm_lead.py`), sẽ chạy thử bằng TC-MF02-c11 ở Tuần 6; Restore dùng kết quả thử của MF-03. Môi trường: [docker compose ps](../images/MF-02/w1-01-moi-truong.png), [add-on](../images/MF-02/w1-02-addon.png).

## 7. Thiết kế dữ liệu (Tuần 2 điền, lấy từ `docs/architecture.md` mục 4.2 và chi tiết hơn)

| Model | Field | Kiểu | Bắt buộc | Mặc định | Ràng buộc / ghi chú |
|---|---|---|---|---|---|
| `crm.lead` | `erp_qualification_state` | Selection (`pending`, `qualified`, `disqualified`) | Có (từ mặc định) | `'pending'` | `readonly=True`, `copy=False`. Trạng thái đánh giá riêng biệt với trạng thái core. |
| `crm.lead` | `erp_need_note` | Text | Theo tham số G0 | - | Nhu cầu học của học viên tại A-Academy. |
| `crm.lead` | `erp_expected_start` | Date | Theo tham số G0 | - | Thời điểm muốn bắt đầu học. |
| `crm.lead` | `erp_fit_level` | Selection (`low`, `medium`, `high`) | Theo tham số G0 | - | Mức phù hợp do nhân viên đánh giá. |
| `crm.lead` | `erp_disqualify_reason` | Text | Khi loại | - | `readonly=True`, `copy=False`. Lưu lý do loại từ wizard. |
| `crm.lead` | `erp_qualified_by` | Many2one (`res.users`) | Không | - | `readonly=True`, `copy=False`. Người thực hiện đánh giá Đủ điều kiện. |
| `crm.lead` | `erp_qualified_date` | Datetime | Không | - | `readonly=True`, `copy=False`. Thời điểm đánh giá Đủ điều kiện. |
| `erp.crm.disqualify.wizard` | `lead_id` | Many2one (`crm.lead`) | Có | `default_lead_id` | TransientModel – lead cần loại. |
| `erp.crm.disqualify.wizard` | `reason` | Text | Có | - | Không được rỗng hoặc toàn khoảng trắng. |

**Tham số cấu hình (`data/mf02_params.xml`, `noupdate="1"`):**
- `erp_crm_student.qualify_required_fields`: `erp_need_note,erp_expected_start,erp_fit_level` (điều kiện "email hoặc SĐT" kiểm tra cố định trong code)

**Phương thức / nút bấm:**

| Tên | Gọi từ đâu | Kiểm tra gì | Làm gì | Lỗi trả về |
|---|---|---|---|---|
| `action_erp_qualify()` | Nút "Đủ điều kiện" trên header form `crm.lead` | 1. Đã là `opportunity` chưa<br>2. Đủ field trong `qualify_required_fields` và có `email_from` hoặc `phone` (không bỏ qua dù AI score cao)<br>3. `erp_fit_level != 'low'`<br>4. Khóa dòng lead rồi kiểm tra lại `type` | Tìm khách theo email (`_find_matching_partner`), không thấy thì theo `phone_sanitized`, gán/tạo khách (`_handle_partner_assignment`), gọi `convert_opportunity()`, ghi `qualified`, `qualified_by`, `qualified_date`, `message_post`. | `UserError` MSG-05 liệt kê tiêu chí thiếu, hoặc gợi ý dùng nút "Không phù hợp"; bấm lặp: thông báo MSG-07. |
| `action_erp_open_disqualify()` | Nút "Không phù hợp" trên header form `crm.lead` | Quyền truy cập trên bản ghi `crm.lead` | Trả về action mở wizard `erp.crm.disqualify.wizard` (`target="new"`) với context `default_lead_id`. | `AccessError` nếu không có quyền. |
| `action_confirm()` | Nút "Xác nhận" trên form `erp.crm.disqualify.wizard` | `reason` không rỗng / không toàn khoảng trắng | Gọi `lead.action_set_lost(lost_reason_id=self.env.ref('erp_crm_student.mf03_lost_reason_not_fit').id)`, ghi `erp_qualification_state='disqualified'`, `erp_disqualify_reason=reason`, `message_post` kèm lý do. | `UserError` MSG-06: "Vui lòng nhập lý do loại lead." |
| `action_restore()` (kế thừa) | Wizard "Mở lại" của MF-03 | Như MF-03 (bắt buộc lý do) | Gọi `super()`; nếu `erp_qualification_state == 'disqualified'` thì đặt lại `'pending'` | – |

## 8. Phân quyền của luồng (Tuần 2 điền)

| Model | Nhóm | R | W | C | D | Record rule |
|---|---|---|---|---|---|---|
| `crm.lead` | `sales_team.group_sale_salesman` | 1 | 1 | 1 | 0 | Native **Personal Leads**: `['|', ('user_id', '=', user.id), ('user_id', '=', False)]` |
| `crm.lead` | `sales_team.group_sale_manager` | 1 | 1 | 1 | 1 | Native **All Leads** |
| `erp.crm.disqualify.wizard` | `sales_team.group_sale_salesman` | 1 | 1 | 1 | 0 | Khai báo ACL trong `security/mf02/ir.model.access.csv` |
| `erp.crm.disqualify.wizard` | `sales_team.group_sale_manager` | 1 | 1 | 1 | 0 | Khai báo ACL trong `security/mf02/ir.model.access.csv` |

## 9. Kiểm thử

- Test case thủ công: `docs/test-cases/MF-02.md` (Tuần 2 viết, Tuần 6 chạy)
- Test tự động: `custom_addons/erp_crm_student/tests/` (Tuần 5)

## 10. Kết quả triển khai và hạn chế (Tuần 7 điền)

| Hạng mục | Trạng thái (✅/⚠️/❌) | Ghi chú |
|---|---|---|
| Luồng chính | | |
| Ngoại lệ | | |
| Phân quyền | | |
| Chống trùng | | |
| CRM-AC-02 | | |

Hạn chế còn tồn tại:

-

## Phụ lục – Kế hoạch dữ liệu demo chung (chuẩn bị cho Tuần 3 `demo/common_demo.xml`)

### A.1 Danh sách 5 user test (`res.users`)

| XML ID | Login | Tên hiển thị | Nhóm quyền | Đội |
|---|---|---|---|---|
| `common_user_tv_a` | `tv_a` | Nguyễn Minh Anh | `base.group_user`, `sales_team.group_sale_salesman` | `common_team_english` |
| `common_user_tv_b` | `tv_b` | Trần Quốc Bảo | `base.group_user`, `sales_team.group_sale_salesman` | `common_team_english` |
| `common_user_tv_c` | `tv_c` | Lê Thu Trang | `base.group_user`, `sales_team.group_sale_salesman` | `common_team_it` |
| `common_user_cs_a` | `cs_a` | Phạm Thảo Vy | `base.group_user`, `sales_team.group_sale_salesman`, `erp_crm_student.group_crm_care` | `common_team_english` |
| `common_user_ql` | `ql` | Hoàng Đức Mạnh | `base.group_user`, `sales_team.group_sale_manager` | Cả 2 đội |

### A.2 Danh sách 2 đội (`crm.team`) & 4 nguồn (`utm.source`)
- Đội: `common_team_english` (Đội Tiếng Anh), `common_team_it` (Đội Tin học).
- Nguồn: `common_source_facebook` (Facebook A-Academy), `common_source_website` (Website A-Academy), `common_source_seminar` (Hội thảo), `common_source_referral` (Giới thiệu).

### A.3 Danh sách 30 lead giả lập (`common_lead_01` … `common_lead_30`)

| XML ID | Họ tên | Email | SĐT | Nguồn | Khóa học quan tâm | Đội | Ghi chú trùng / đặc biệt |
|---|---|---|---|---|---|---|---|
| `common_lead_01` | Nguyễn Văn An | `an.nguyen@example.com` | `0900000001` | Facebook | IELTS 6.5 | Tiếng Anh | Cặp nghi trùng 1 (có dấu) |
| `common_lead_02` | Nguyen Van An | `an.nguyen@example.com` | `0900000001` | Website | IELTS 6.5 | Tiếng Anh | Cặp nghi trùng 1 (không dấu) |
| `common_lead_03` | Trần Thị Bích | `bich.tran@example.com` | `0900000003` | Hội thảo | TOEIC 750 | Tiếng Anh | Lead chuẩn |
| `common_lead_04` | Lê Minh Châu | `giadinh.le@example.com` | `0900000004` | Giới thiệu | Tiếng Anh giao tiếp | Tiếng Anh | Cặp nghi trùng 2 (cùng email gia đình) |
| `common_lead_05` | Lê Hoàng Nam | `giadinh.le@example.com` | `0900000005` | Giới thiệu | Tin học văn phòng | Tin học | Cặp nghi trùng 2 (cùng email gia đình) |
| `common_lead_06` | Phạm Gia Huy | `huy.pham@example.com` | `0900000006` | Facebook | Python cơ bản | Tin học | Cặp nghi trùng 3 (đổi SĐT) |
| `common_lead_07` | Phạm Gia Huy | `huy.pham@example.com` | `0900000099` | Website | Python cơ bản | Tin học | Cặp nghi trùng 3 (đổi SĐT) |
| `common_lead_08` | Võ Thị Dung | `dung.vo1@example.com` | `0900000008` | Website | Excel nâng cao | Tin học | Cặp nghi trùng 4 (trùng tên khác người) |
| `common_lead_09` | Võ Thị Dung | `dung.vo2@example.com` | `0900000009` | Hội thảo | IELTS 5.5 | Tiếng Anh | Cặp nghi trùng 4 (trùng tên khác người) |
| `common_lead_10` | Đỗ Quang Khải | `khai.do@example.com` | `0900000010` | Facebook | Lập trình Web | Tin học | Lead chuẩn |
| `common_lead_11` | Bùi Lan Anh | `lananh.bui@example.com` | `0900000011` | Website | Tiếng Anh giao tiếp | Tiếng Anh | Lead chuẩn |
| `common_lead_12` | Ngô Tuấn Kiệt | `kiet.ngo@example.com` | `0900000012` | Hội thảo | SQL & Power BI | Tin học | Lead chuẩn |
| `common_lead_13` | Dương Ngọc Mai | `mai.duong@example.com` | `0900000013` | Giới thiệu | TOEIC 600 | Tiếng Anh | Lead chuẩn |
| `common_lead_14` | Lý Thanh Tùng | `tung.ly@example.com` | `0900000014` | Facebook | IELTS 7.0 | Tiếng Anh | Lead chuẩn |
| `common_lead_15` | Hồ Mỹ Linh | `linh.ho@example.com` | `0900000015` | Website | Tin học văn phòng | Tin học | Lead chuẩn |
| `common_lead_16` | Đặng Quốc Huy | `huy.dang@example.com` | `0900000016` | Hội thảo | Java Spring | Tin học | Lead chuẩn |
| `common_lead_17` | Vũ Khánh Hà | `ha.vu@example.com` | `0900000017` | Giới thiệu | IELTS 6.0 | Tiếng Anh | Lead chuẩn |
| `common_lead_18` | Phan Đức Anh | `anh.phan@example.com` | `0900000018` | Facebook | Tiếng Anh mất gốc | Tiếng Anh | Lead chuẩn |
| `common_lead_19` | Trương Gia Bảo | `bao.truong@example.com` | `0900000019` | Website | C++ căn bản | Tin học | Lead chuẩn |
| `common_lead_20` | Hoàng Thùy Dương | `duong.hoang@example.com` | `0900000020` | Hội thảo | TOEIC 800 | Tiếng Anh | Lead chuẩn |
| `common_lead_21` | Mai Xuân Trường | `truong.mai@example.com` | `0900000021` | Giới thiệu | Excel văn phòng | Tin học | Lead chuẩn |
| `common_lead_22` | Tạ Yến Nhi | `nhi.ta@example.com` | `0900000022` | Facebook | IELTS Cấp tốc | Tiếng Anh | Lead chuẩn |
| `common_lead_23` | Cao Minh Triết | `triet.cao@example.com` | `0900000023` | Website | Data Analytics | Tin học | Lead chuẩn |
| `common_lead_24` | Đinh Thị Hạnh | `hanh.dinh@example.com` | `0900000024` | Hội thảo | Tiếng Anh trẻ em | Tiếng Anh | Lead chuẩn |
| `common_lead_25` | Trịnh Hoàng Sơn | `son.trinh@example.com` | `0900000025` | Giới thiệu | ReactJS | Tin học | Lead chuẩn |
| `common_lead_26` | Lâm Ngọc Hân | `han.lam@example.com` | `0900000026` | Facebook | TOEIC 500 | Tiếng Anh | Lead chuẩn |
| `common_lead_27` | Chu Văn Tài | `tai.chu@example.com` | `0900000027` | Website | Tin học MOS | Tin học | Lead chuẩn |
| `common_lead_28` | Quách Phương Vy | `vy.quach@example.com` | `0900000028` | Hội thảo | IELTS 6.5 | Tiếng Anh | Lead chuẩn |
| `common_lead_29` | Phùng Gia Lộc | `loc.phung@example.com` | `0900000029` | Giới thiệu | Python AI cơ bản | Tin học | Lead chuẩn |
| `common_lead_30` | Đoàn Thảo Nguyên | `nguyen.doan@example.com` | `0900000030` | Facebook | Tiếng Anh giao tiếp | Tiếng Anh | Lead chuẩn |

Cột "Khóa học quan tâm" là tên khóa để đọc cho dễ. Khi code `common_demo.xml`, field `erp_course_interest` (của MF-01) chỉ nhận 6 giá trị nên đổi như sau:

| Giá trị `erp_course_interest` | Khóa trong bảng trên |
|---|---|
| `ielts` | Các khóa IELTS |
| `toeic` | Các khóa TOEIC |
| `tieng_anh_giao_tiep` | Tiếng Anh giao tiếp, mất gốc, trẻ em |
| `tin_hoc_van_phong` | Tin học văn phòng, Excel, MOS |
| `lap_trinh` | Python, Lập trình Web, Java Spring, C++, ReactJS |
| `khac` | SQL & Power BI, Data Analytics |

## Lịch sử thay đổi

| Phiên bản | Ngày | Người sửa | Nội dung |
|---|---|---|---|
| 0.1 | 17/12/2026 | Trần Minh Quân | Tạo khung |
| 0.2 | 21/12/2026 | Phạm Nhật Huy | Điền mục 2, 3, 4, 6; 7 ảnh native |
| 0.3 | 27/12/2026 | Phạm Nhật Huy | Chi tiết hóa mục 3; bổ sung sơ đồ PlantUML mục 5; hoàn thiện mục 7, 8 và Phụ lục dữ liệu demo chung; chỉnh theo G0-B7, G0-B8 |
