# Thư mục AI (Trần Minh Quân)

```
ai/
├── requirements.txt          # thư viện train/evaluate (cài trong venv trên máy)
├── common/                   # metric dùng chung: bootstrap CI, ECE, NDCG...
├── ai01_lead_scoring/        # AI-01: chấm xác suất chuyển đổi
│   ├── configs/              # cấu hình thí nghiệm
│   ├── data/raw/             # Leads.csv (KHÔNG commit)
│   ├── data/processed/       # dữ liệu sau xử lý (KHÔNG commit)
│   └── runs/                 # log, kết quả từng lần chạy (KHÔNG commit)
├── ai02_dedup/               # AI-02: phát hiện trùng
│   └── data/vn_hard_cases.csv  # 40 ca khó soạn riêng (dữ liệu giả, được commit)
└── service/                  # FastAPI phục vụ suy luận nội bộ (Tuần 4)
    └── models/               # artifact model nhỏ (< 5 MB) + registry.json
```

Quy trình và lệnh chi tiết: tài liệu riêng của Leader. Protocol: `docs/ai/experiment_protocol.md`.

## Thứ tự chạy (từ thư mục gốc repo)

```powershell
# AI-01
python ai\ai01_lead_scoring\prepare.py                      # làm sạch + chia tập
python ai\ai01_lead_scoring\eda.py                          # 3 hình EDA
python ai\ai01_lead_scoring\leakage_audit.py                # kiểm tra rò rỉ trên train
python ai\ai01_lead_scoring\train_eval.py --stage val --folds   # 3 rolling fold + chọn C cho Logistic
python ai\ai01_lead_scoring\train_eval.py --stage val           # baseline trên validation

# AI-02
python ai\ai02_dedup\prepare_febrl.py                       # Febrl: chia tập + blocking
python ai\ai02_dedup\gen_vn_synthetic.py --entities 1500    # dữ liệu tên Việt giả lập
python ai\ai02_dedup\build_vn_pairs.py                      # cặp có nhãn train bổ sung + stress test
```

Không chạy `--stage test` cho tới khi khóa cấu hình model (protocol mục 1.4: test chỉ mở 1 lần).
