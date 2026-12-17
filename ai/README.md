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
│   └── data/vn_hard_cases.csv  # 40 ca khó viết tay (dữ liệu giả, được commit)
└── service/                  # FastAPI phục vụ suy luận nội bộ (Tuần 4)
    └── models/               # artifact model nhỏ (< 5 MB) + registry.json
```

Quy trình và lệnh chi tiết: tài liệu riêng của Leader. Protocol: `docs/ai/experiment_protocol.md`.
