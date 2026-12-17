# HƯỚNG DẪN ĐÓNG GÓP – NHÓM A

Repo gốc: `https://github.com/3110tranminhquan-pixel/odoo-crm-a-academy` · Leader: **Trần Minh Quân** · Jira key: **CNPMNA**

File này mô tả cách nhóm làm việc: lịch sprint, quy trình Git, quy tắc code Odoo 19 và cách viết tài liệu.

---

## 1. Quy tắc làm việc nhóm

### 1.1 Lịch mỗi sprint (1 tuần, từ thứ Tư đến thứ Ba)

Sprint bắt đầu thứ Tư vì thứ Tư là buổi học môn Công nghệ phần mềm.

| Ngày | Ai | Việc |
|---|---|---|
| Thứ Tư (buổi học) | Cả nhóm | Bắt đầu sprint mới. Mở Jira xem task của mình (Leader tạo sẵn) |
| Thứ Tư – Chủ nhật | Thành viên | Làm task, gửi group, mở Pull Request |
| **Chủ nhật 23:59** | Thành viên | **HẠN CHÓT**: đã gửi group **và** đã mở Pull Request |
| Sáng thứ Hai | Leader | Review, merge Pull Request |
| Thứ Hai – Thứ Ba | Thành viên | Sửa theo góp ý trên Pull Request (nếu có) |
| Thứ Ba | Leader | Viết báo cáo tuần (`docs/reports/weekly/W0X.md`), báo cáo với thầy, đóng sprint |

Nhóm **không họp** vào thứ Ba như thầy gợi ý. Thay vào đó mọi trao đổi làm trên group chat và Jira.

### 1.2 Lịch 8 sprint

| Sprint | Bắt đầu (thứ Tư) | Hạn nộp 23:59 | Leader kiểm tra | Báo cáo + đóng sprint |
|---|---|---|---|---|
| 1 | T4 16/12/2026 | CN 20/12/2026 | T2 21/12 | T3 22/12 |
| 2 | T4 23/12/2026 | CN 27/12/2026 | T2 28/12 | T3 29/12 |
| 3 | T4 30/12/2026 | CN 03/01/2027 | T2 04/01 | T3 05/01 |
| 4 | T4 06/01/2027 | CN 10/01/2027 | T2 11/01 | T3 12/01 |
| 5 | T4 13/01/2027 | CN 17/01/2027 | T2 18/01 | T3 19/01 |
| 6 | T4 20/01/2027 | CN 24/01/2027 | T2 25/01 | T3 26/01 |
| 7 | T4 27/01/2027 | CN 31/01/2027 (khóa code) | T2 01/02 | T3 02/02 |
| 8 | T4 03/02/2027 (task giao sớm từ T2 01/02) | **T5 04/02/2027** (dời sớm vì Tết 06/02) | T5–T6 | Báo cáo tổng kết |

### 1.3 Gửi group trước, chốt rồi mới lên GitHub

1. Làm xong task → đẩy lên **fork của mình** (bước 4.6). Đây là chỗ nháp riêng, không ảnh hưởng ai.
2. Gửi tin nhắn vào group theo đúng mẫu ở mục 4.7 (link nhánh, ảnh chụp, checklist).
3. Chờ chốt: Leader thả ✅ hoặc trả lời "OK".
   - Có góp ý → sửa → gửi lại.
   - Nếu tới **22:00 Chủ nhật** Leader vẫn chưa phản hồi thì được mở Pull Request luôn để kịp hạn, ghi "Chưa được chốt" trong mô tả PR.
4. Được chốt → mở Pull Request vào repo gốc (mục 4.8).

### 1.4 Tiêu chí hoàn thành (Definition of Done)

Một task chỉ được kéo sang **Done** khi:

1. Code cài/nâng cấp add-on không lỗi, test tự động của luồng chạy đạt (mục 6.2).
2. Tên field/model/file đúng `docs/architecture.md`; cú pháp Odoo 19 đúng mục 5.
3. Tài liệu của luồng đã cập nhật (`docs/flows/`, `docs/test-cases/`, ảnh minh chứng thật).
4. Pull Request có mã Jira, điền đủ mẫu PR, đã được Leader review và merge.
5. Không commit `.env`, `config/odoo.conf`, file `.db`, mật khẩu hay dữ liệu cá nhân thật.

### 1.5 Trạng thái task trên Jira

Thứ tự: **To Do → Assigned → In Progress → Review → Test → Done**

| Khi nào | Ai kéo | Kéo sang |
|---|---|---|
| Leader tạo task, giao người | Leader | Assigned |
| Bắt đầu làm | Thành viên | In Progress |
| Đã gửi group + mở Pull Request | Thành viên | Review (dán link PR vào comment của task) |
| Leader merge xong, đang kiểm tra lại trên máy | Leader | Test |
| Kiểm tra đạt | Leader | Done |

Mỗi task Jira phải có: mô tả, người làm (Assignee), người tạo (Reporter), nhãn (Labels: `W1`…`W8`, `MF-01`…`MF-07`) và **comment** ghi kết quả + link PR.

### 1.6 Quy tắc đặt tên task, commit, Pull Request

Tên task Jira: **`<HẠNG MỤC> <MÃ LUỒNG> – <Nội dung>`**. Số tuần không ghi vào tên (đã có sprint và nhãn `W1`…`W8`).

| Hạng mục | Dùng cho | Ví dụ |
|---|---|---|
| `SETUP` | Khởi tạo repo, môi trường | `SETUP – Khởi tạo repository và môi trường Docker` |
| `SRS` | Phân tích hiện trạng, yêu cầu (tuần 1) | `SRS MF-03 – Phân tích hiện trạng luồng Quản lý pipeline và giai đoạn cơ hội` |
| `DESIGN` | Đặc tả chi tiết, sơ đồ, thiết kế dữ liệu (tuần 2) | `DESIGN MF-03 – Đặc tả chi tiết, sơ đồ, thiết kế dữ liệu và test case` |
| `DEV` | Lập trình (tuần 3–5) | `DEV MF-03 – Xây dựng field, view, dữ liệu cấu hình và ACL` |
| `TEST` | Kiểm thử (tuần 6) | `TEST MF-03 – Kiểm thử chức năng, kiểm thử chéo và sửa lỗi` |
| `DOC` | Tài liệu, hướng dẫn, video (tuần 7) | `DOC MF-03 – Hoàn thiện tài liệu, hướng dẫn sử dụng và video demo` |
| `RELEASE` | Kiểm tra bản phát hành, demo (tuần 8) | `RELEASE MF-03 – Kiểm tra bản phát hành, slide và kịch bản demo` |
| `AI` | Phần AI-01, AI-02 | `AI – Khảo sát dữ liệu AI-01, AI-02 và dự thảo quyết định G0` |
| `BUG` | Lỗi phát hiện khi kiểm thử (loại Bug) | `BUG MF-03 – Không chặn chuyển giai đoạn khi thiếu trường bắt buộc` |

Commit và tiêu đề Pull Request: **`<Mã Jira> <tên task>`**, ví dụ `CNPMNA-21 DESIGN MF-01 – Đặc tả chi tiết, sơ đồ, thiết kế dữ liệu và test case`. Commit nhỏ trong tuần có thể ghi ngắn hơn nhưng luôn bắt đầu bằng mã Jira.

---

## 2. Cài môi trường lần đầu (Windows 10/11)

Làm đúng thứ tự. Gặp lỗi thì chụp màn hình gửi group.

### 2.1 Cài phần mềm

1. **Git**: tải ở https://git-scm.com/download/win, cài mặc định. Mở PowerShell gõ `git --version` thấy số phiên bản là được.
2. Khai báo tên cho Git (chỉ làm 1 lần):
   ```powershell
   git config --global user.name "Ho Ten Khong Dau"
   git config --global user.email "email-dang-ky-github@gmail.com"
   ```
3. **VS Code**: https://code.visualstudio.com, cài thêm extension "Python" và "XML" (Red Hat).
4. **WSL 2**: mở PowerShell bằng **Run as administrator**:
   ```powershell
   wsl --install --no-distribution
   ```
   Lỗi mạng ("connection terminated") thì chạy lại lệnh. Xong thì **khởi động lại máy**, rồi mở PowerShell thường chạy `wsl --update`.
5. **Docker Desktop**: https://www.docker.com/products/docker-desktop, cài với tùy chọn WSL 2. Mở Docker Desktop, bấm Skip nếu hỏi đăng nhập, đợi góc dưới trái báo **Engine running**.
6. Nếu Docker báo lỗi virtualization: Task Manager → Performance → CPU → dòng Virtualization phải là **Enabled**. Nếu Disabled thì vào BIOS bật Intel VT-x/AMD-V (hỏi group, ghi rõ hãng laptop).

### 2.2 Tạo tài khoản và nhận lời mời

1. Có tài khoản GitHub. Gửi username GitHub vào group để Leader mời vào repo (Collaborator).
2. Mở email "invited you to collaborate" → **Accept invitation** (hạn 7 ngày).
3. Mở email mời Jira của Atlassian → **Accept** → vào space "Công nghệ phần mềm Nhóm A".

### 2.3 Fork và clone

1. Vào `https://github.com/3110tranminhquan-pixel/odoo-crm-a-academy` → nút **Fork** (góc trên phải) → Owner chọn tài khoản của mình → **Create fork**.
2. Mở PowerShell (KHÔNG phải ở `C:\WINDOWS\System32`):
   ```powershell
   cd $HOME\Documents
   git clone https://github.com/<username-cua-ban>/odoo-crm-a-academy.git
   cd odoo-crm-a-academy
   git remote add upstream https://github.com/3110tranminhquan-pixel/odoo-crm-a-academy.git
   git remote -v
   ```
   Lệnh cuối phải thấy 2 dòng `origin` (fork của mình) và 2 dòng `upstream` (repo gốc).

### 2.4 Chạy Odoo

1. Tạo file cấu hình thật (2 file này đã bị `.gitignore` chặn, không bao giờ bị đẩy lên GitHub):
   ```powershell
   copy .env.example .env
   copy config\odoo.conf.example config\odoo.conf
   notepad .env
   notepad config\odoo.conf
   ```
   Trong `.env` đổi `CHANGE_ME_DB_PASSWORD` thành mật khẩu chỉ gồm chữ và số. Trong `odoo.conf` đổi `CHANGE_ME_MASTER_PASSWORD` thành mật khẩu khác. Lưu lại (Ctrl+S).
2. Chạy:
   ```powershell
   docker compose up -d
   docker compose ps
   ```
   Thấy `db` (healthy) và `web` đang chạy là được. Lần đầu tải image mất vài phút.
3. Mở `http://localhost:8069`, điền:
   - Master Password: mật khẩu trong `odoo.conf`
   - Database Name: `odoo_lab`
   - Email: `admin@nhoma.test`, Password: tự đặt (ghi lại)
   - Language: **English (US)** (bắt buộc, xem G0-P6); Country: Vietnam
   - **Demo data: KHÔNG tick**
   - Bấm **Create database**, đợi 1–2 phút.
4. Cài app native: vào **Apps** → tìm **CRM** → Activate; tìm **Sales** → Activate.
5. Bật Lead: **CRM → Configuration → Settings** → tick **Leads** → Save.
6. Bật **Developer Mode**: Settings → kéo xuống cuối → **Activate the developer mode**.
7. Cài add-on của nhóm: **Apps → Update Apps List → Update** → xóa bộ lọc "Apps" trên ô tìm kiếm → tìm `ERP CRM Student` → **Activate**.

---

## 3. Cấu trúc repo

```
odoo-crm-a-academy/
├── README.md                 # giới thiệu, chạy nhanh, bảng tiến độ
├── CONTRIBUTING.md           # file này
├── compose.yaml  .env.example  config/odoo.conf.example  .gitignore
├── custom_addons/erp_crm_student/   # add-on Odoo của nhóm
├── ai/                       # code AI của Leader
├── docs/
│   ├── SRS.md  architecture.md  G0_decisions.md  security-matrix.md
│   ├── test-plan.md  deployment-guide.md
│   ├── flows/MF-0X.md        # phân tích + thiết kế từng luồng (mỗi người 1 file)
│   ├── test-cases/MF-0X.md   # test case thủ công từng luồng
│   ├── user-guide/MF-0X.md   # hướng dẫn sử dụng từng luồng
│   ├── images/MF-0X/         # ảnh chụp màn hình của từng luồng
│   ├── diagrams/             # file sơ đồ gốc (nếu vẽ bằng draw.io)
│   ├── ai/                   # tài liệu AI
│   └── reports/weekly/       # báo cáo tuần của Leader
└── .github/PULL_REQUEST_TEMPLATE.md
```

**Chỉ được sửa file của mình** (xem `docs/architecture.md` mục 4). File dùng chung chỉ thêm dòng vào khối tên mình.

---

## 4. Quy trình làm một task mỗi tuần

### 4.1 Lấy mã task trên Jira

Mở Jira → sprint hiện tại → task tên mình, ví dụ `CNPMNA-21 DESIGN MF-01 – Đặc tả chi tiết, sơ đồ, thiết kế dữ liệu và test case`. Ghi lại mã `CNPMNA-21`. Kéo task sang **In Progress**.

### 4.2 Cập nhật code mới nhất từ repo gốc

```powershell
cd $HOME\Documents\odoo-crm-a-academy
git checkout main
git fetch upstream
git merge upstream/main
git push origin main
```

### 4.3 Tạo nhánh mới cho task

Tên nhánh: `w<số tuần>-<mã luồng>-<mô-tả-ngắn>` (chữ thường, không dấu, gạch ngang).
```powershell
git checkout -b w2-mf01-dac-ta-chi-tiet
```

### 4.4 Làm việc

- Tài liệu: sửa/tạo file `.md` bằng VS Code.
- Code: sửa trong `custom_addons/erp_crm_student/`, sau đó nâng cấp add-on để thử (mục 6.1).
- Ảnh minh chứng: lưu vào `docs/images/MF-0X/`, tên file dạng `w2-01-mo-ta.png`.

### 4.5 Commit

Mỗi commit **bắt buộc** bắt đầu bằng mã Jira:
```powershell
git status
git add docs/flows/MF-01.md docs/test-cases/MF-01.md docs/images/MF-01
git commit -m "CNPMNA-21 DESIGN MF-01 – Đặc tả chi tiết, sơ đồ, thiết kế dữ liệu và test case"
```
- Không dùng `git add .` nếu chưa xem `git status`. Không được để `.env`, `config/odoo.conf`, file `.db`, file dữ liệu thật trong danh sách.
- Mỗi commit một ý, mô tả ngắn gọn.

### 4.6 Đẩy lên fork của mình

```powershell
git push -u origin w2-mf01-dac-ta-chi-tiet
```
Lần đầu Git sẽ hỏi đăng nhập GitHub: chọn **Sign in with your browser**.

### 4.7 Gửi group (bắt buộc trước khi mở Pull Request)

Mẫu tin nhắn:
```
CNPMNA-21 DESIGN MF-01 – Đặc tả chi tiết, sơ đồ, thiết kế dữ liệu và test case (Bảo)
Link nhánh: https://github.com/<username>/odoo-crm-a-academy/tree/w2-mf01-dac-ta-chi-tiet
Đã làm:
- ...
- ...
Tự kiểm tra (checklist của task): đã đạt X/Y mục
Chưa làm được / vướng: ...
(đính kèm 1–3 ảnh chụp quan trọng)
```

### 4.8 Mở Pull Request vào repo gốc

1. Mở fork của mình trên GitHub → bấm **Compare & pull request** (hoặc tab Pull requests → New pull request).
2. Kiểm tra: **base repository** = `3110tranminhquan-pixel/odoo-crm-a-academy`, **base** = `main`; **head repository** = fork của mình, **compare** = nhánh vừa push.
3. Tiêu đề: `CNPMNA-21 DESIGN MF-01 – Đặc tả chi tiết, sơ đồ, thiết kế dữ liệu và test case` (đúng tên task, mục 1.6).
4. Điền mẫu mô tả có sẵn (từ `.github/PULL_REQUEST_TEMPLATE.md`).
5. Bấm **Create pull request**. Dán link PR vào comment của task Jira, kéo task sang **Review**.

### 4.9 Sửa theo góp ý

Leader comment trên PR → sửa trên **cùng nhánh** → commit → `git push`. PR tự cập nhật, không mở PR mới.

### 4.10 Khi bị xung đột (conflict)

GitHub báo "This branch has conflicts":
```powershell
git checkout w2-mf01-dac-ta-chi-tiet
git fetch upstream
git merge upstream/main
```
Mở file bị xung đột trong VS Code. Với file dùng chung (`__manifest__.py`, `__init__.py`): **giữ cả hai phần** (dòng của mình và dòng của người khác), xóa các dấu `<<<<<<<`, `=======`, `>>>>>>>`. Sau đó:
```powershell
git add <file>
git commit -m "CNPMNA-21 merge upstream main"
git push
```

### 4.11 Sau khi PR được merge

```powershell
git checkout main
git fetch upstream
git merge upstream/main
git push origin main
git branch -d w2-mf01-dac-ta-chi-tiet
```

---

## 5. Quy tắc code Odoo 19 (đã đối chiếu source 19.0)

### 5.1 Python

```python
from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError


class CrmLead(models.Model):
    _inherit = "crm.lead"

    erp_source_ref = fields.Char(string="Mã nguồn", copy=False, index=True)

    # Odoo 19: dùng models.Constraint, KHÔNG dùng _sql_constraints
    _erp_intake_key_uniq = models.Constraint(
        "UNIQUE(erp_intake_key)",
        "Lead từ nguồn này đã được tiếp nhận trước đó.",
    )

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        return records

    @api.constrains("erp_source_ref")
    def _check_erp_source_ref(self):
        for lead in self:
            if lead.erp_source_ref and len(lead.erp_source_ref) > 64:
                raise ValidationError(_("Mã nguồn tối đa 64 ký tự."))
```

- Kế thừa model có sẵn bằng `_inherit = "crm.lead"` (không có `_name`). Model mới có `_name = "erp.crm.xxx"` và `_description`.
- Field mới trên model có sẵn bắt đầu bằng `erp_`.
- Ghi đè hàm có sẵn phải gọi `super()` đúng 1 lần và giữ nguyên tham số.
- Ràng buộc nghiệp vụ dùng `@api.constrains` hoặc `models.Constraint`. `onchange`, `readonly`, `invisible` chỉ là hỗ trợ giao diện.
- **Cấm**: `sudo()` để né lỗi quyền; `self.env.cr.commit()`; SQL viết tay; `write({"state": ...})` để nhảy trạng thái core; sửa file trong thư mục Odoo gốc.

### 5.2 XML view

```xml
<odoo>
    <record id="mf01_crm_lead_view_form_inherit" model="ir.ui.view">
        <field name="name">crm.lead.form.mf01</field>
        <field name="model">crm.lead</field>
        <field name="inherit_id" ref="crm.crm_lead_view_form"/>
        <field name="arch" type="xml">
            <xpath expr="//field[@name='tag_ids']" position="after">
                <field name="erp_source_ref"/>
                <field name="erp_consent_contact" invisible="type == 'opportunity'"/>
            </xpath>
        </field>
    </record>
</odoo>
```

- Odoo 19 dùng thẻ **`<list>`**, không dùng `<tree>`.
- **Không dùng** `attrs=` và `states=`. Dùng biểu thức trực tiếp: `invisible="..."`, `readonly="..."`, `required="..."`.
- View gốc của CRM (đã kiểm tra): form `crm.crm_lead_view_form`; list cơ hội `crm.crm_case_tree_view_oppor`; list lead `crm.crm_case_tree_view_leads`; tìm kiếm `crm.view_crm_case_leads_filter`; kanban `crm.crm_case_kanban_view_leads`.
- Trước khi viết `xpath`, bật Developer Mode → mở form → biểu tượng con bọ → **Edit View: Form** để xem tên field thật. Không đoán.
- Menu của model mới đặt trong file view của luồng mình, cha là `crm.crm_menu_root` (menu CRM) hoặc `crm.crm_menu_config` (Cấu hình).

### 5.3 Phân quyền

- File ACL của luồng: `security/mf0X/ir.model.access.csv` (tên file bắt buộc đúng là `ir.model.access.csv`):
  ```csv
  id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
  access_erp_crm_stage_history_user,erp.crm.stage.history user,model_erp_crm_stage_history,sales_team.group_sale_salesman,1,0,0,0
  access_erp_crm_stage_history_manager,erp.crm.stage.history manager,model_erp_crm_stage_history,sales_team.group_sale_manager,1,1,1,1
  ```
- Nhóm quyền Odoo 19 dùng `privilege_id`, **không** dùng `category_id`.
- Không cấp ACL rộng cho model có sẵn (`crm.lead`) chỉ để code chạy.
- Model mới bắt buộc có ACL, nếu không Odoo báo lỗi khi cài.

### 5.4 Test tự động

```python
from odoo.tests import TransactionCase, tagged
from odoo.tests.common import new_test_user
from odoo.exceptions import AccessError, UserError, ValidationError


@tagged("post_install", "-at_install", "erp_crm_student")
class TestMf01LeadIntake(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.salesman = new_test_user(
            cls.env, login="mf01_sales",
            groups="base.group_user,sales_team.group_sale_salesman",
        )

    def test_01_same_source_ref_not_duplicated(self):
        Lead = self.env["crm.lead"].with_user(self.salesman)
        # ...
```

- Test bằng **user thường** (`with_user`), không chạy toàn bộ bằng admin.
- Mỗi luồng tối thiểu 8 test: đường chính, chống trùng, thiếu dữ liệu, sai quyền, user khác, ngoại lệ của luồng.
- Thêm `from . import test_mf0X_...` vào `tests/__init__.py` trong khối tên mình, nếu không test không chạy.

### 5.5 Thứ tự khai báo trong `__manifest__.py`

`security/groups.xml` → `security/mf0X/ir.model.access.csv` → `security/mf0X_rules.xml` → `data/...` → `views/...` (view của wizard nằm sau view chính). Demo khai báo trong `"demo"`, không phải `"data"`.

---

## 6. Lệnh hay dùng

Chạy trong thư mục repo.

### 6.1 Nâng cấp add-on sau khi sửa code

Cách 1 (giao diện, dùng khi chỉ sửa XML/Python nhỏ):
```powershell
docker compose restart web
```
Rồi vào **Apps** → tìm `ERP CRM Student` → dấu ⋮ → **Upgrade**.

Cách 2 (dòng lệnh, xem được lỗi đầy đủ):
```powershell
docker compose stop web
docker compose run --rm web odoo -d odoo_lab -u erp_crm_student --stop-after-init
docker compose start web
```

### 6.2 Chạy test tự động

```powershell
docker compose stop web
docker compose run --rm web odoo -d odoo_test -i erp_crm_student --test-enable --test-tags /erp_crm_student --stop-after-init
docker compose start web
```
- Database `odoo_test` được tạo tự động lần đầu. Lần sau đổi `-i` thành `-u`.
- Kết quả cuối log phải có dòng dạng `0 failed, 0 error(s) of N tests`. Chụp màn hình dòng này làm minh chứng.

### 6.3 Kiểm tra dữ liệu demo

Database `odoo_lab` tạo không có demo nên file trong thư mục `demo/` **không** được nạp vào đó. Để kiểm tra dữ liệu demo của mình, dùng database riêng `odoo_demo`:
```powershell
docker compose stop web
docker compose run --rm web odoo -d odoo_demo -i erp_crm_student --with-demo --stop-after-init
docker compose start web
```
Lần sau đổi `-i` thành `-u`. Mở `localhost:8069`, chọn database `odoo_demo` (đăng nhập `admin` / `admin`, chỉ dùng trên máy mình), kiểm tra dữ liệu demo hiển thị đúng.

### 6.4 Xem log khi lỗi

```powershell
docker compose logs --tail 100 web
```

### 6.5 Tắt / bật

```powershell
docker compose stop     # tắt, giữ dữ liệu
docker compose start    # bật lại
```
**Không** chạy `docker compose down -v` (xóa sạch database) trừ khi Leader yêu cầu.

---

## 7. Quy tắc viết tài liệu

- Viết tiếng Việt có dấu, file Markdown `.md`.
- Mỗi file có đầu mục: tên, người viết, ngày, phiên bản.
- Sơ đồ vẽ bằng **PlantUML** viết thẳng trong file `.md` (khối ```` ```plantuml ````) hoặc draw.io (lưu file gốc `.drawio` vào `docs/diagrams/` và ảnh `.png` vào `docs/images/MF-0X/`).
- Ảnh chụp phải là ảnh thật từ máy mình, thấy rõ dữ liệu, cắt bỏ phần thừa.
- Không ghi mật khẩu thật, email/SĐT thật của ai vào tài liệu.

---

## 8. Dùng công cụ AI hỗ trợ

Nhóm được dùng công cụ AI để hỗ trợ viết code và tài liệu, với các điều kiện:

1. Người làm task chịu trách nhiệm toàn bộ nội dung: tự chạy thử mọi đoạn code, tự đọc lại tài liệu.
2. Không đổi tên field/model/file khác với `docs/architecture.md`. Muốn đổi phải thống nhất trong nhóm trước.
3. Tài liệu phải đúng bối cảnh A-Academy, không để câu chung chung.
4. AI hay viết cú pháp Odoo cũ (`<tree>`, `attrs`, `_sql_constraints`, `category_id`). Gặp là sửa theo mục 5.

---

## 9. Lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| `Permission denied` khi `git clone` | Đang đứng ở `C:\WINDOWS\System32`. Chạy `cd $HOME\Documents` trước |
| `docker: command not found` / `Cannot connect to the Docker daemon` | Mở Docker Desktop, đợi Engine running, mở PowerShell mới |
| `WSL is not installed` | Làm lại mục 2.1 bước 4 |
| Không thấy add-on trong Apps | Update Apps List, xóa bộ lọc "Apps", kiểm tra thư mục `custom_addons/erp_crm_student/__manifest__.py` |
| `ParseError` khi cài/nâng cấp | Đọc dòng lỗi trong log: sai tên field, sai thẻ XML, dùng `<tree>`/`attrs` |
| `Field ... does not exist` | Chưa import file Python trong `models/__init__.py` hoặc sai tên field |
| `No matching record found for external id` | Sai XML ID hoặc khai báo file sai thứ tự trong manifest |
| `AccessError` | Thiếu ACL/record rule. Không sửa bằng `sudo()` |
| Port 8069 đã dùng | Đổi `ODOO_PORT=8070` trong `.env`, chạy `docker compose up -d`, mở `localhost:8070` |
| Git hỏi tên/email | Làm lại mục 2.1 bước 2 |
