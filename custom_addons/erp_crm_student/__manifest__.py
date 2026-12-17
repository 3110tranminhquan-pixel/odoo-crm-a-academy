# -*- coding: utf-8 -*-
# Add-on custom CRM cho Trung tâm đào tạo A-Academy (giả lập) - Nhóm A, môn Công nghệ phần mềm.
#
# QUY TẮC SỬA FILE NÀY (file dùng chung):
#   - Mỗi người CHỈ thêm dòng vào đúng khối có tên mình (MF-0X). Không sửa khối của người khác.
#   - Thứ tự nạp: groups -> ACL -> record rules -> data -> views -> wizard views -> menus.
#   - Thêm file nào thì file đó phải tồn tại thật, nếu không add-on sẽ không cài được.
{
    "name": "ERP CRM Student - Nhóm A",
    "version": "19.0.1.0.0",
    "summary": "CRM cho trung tâm đào tạo: tiếp nhận lead, đánh giá, pipeline, chăm sóc, bàn giao báo giá, AI chấm điểm và phát hiện trùng",
    "category": "Sales/CRM",
    "author": "CNPM Nhóm A - UTH",
    "license": "LGPL-3",
    "depends": ["crm", "sale_crm"],
    "data": [
        # --- CHUNG: nhóm quyền (Bảo phụ trách) - luôn đứng đầu ---
        "security/groups.xml",

        # --- MF-01 (Mai Hoàng Bảo) ---

        # --- MF-02 (Phạm Nhật Huy) ---

        # --- MF-03 (Nguyễn Tấn Linh) ---

        # --- MF-04 (Phan Ngọc Gia Ngân) ---

        # --- MF-05 (Đinh Duy Phúc) ---

        # --- MF-06 / MF-07 AI (Trần Minh Quân) ---

        # --- CHUNG: menu (Quân gộp ở cuối) ---
    ],
    "demo": [
        # --- CHUNG: dữ liệu demo dùng chung (Huy) - luôn đứng đầu ---
        # "demo/common_demo.xml",
        # --- MF-01 (Bảo) ---
        # --- MF-02 (Huy) ---
        # --- MF-03 (Linh) ---
        # --- MF-04 (Ngân) ---
        # --- MF-05 (Phúc) ---
        # --- MF-06 / MF-07 (Quân) ---
    ],
    "installable": True,
    "application": False,
}
