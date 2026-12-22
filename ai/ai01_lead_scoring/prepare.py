# AI-01: lam sach + chia du lieu X Education
# chay: python ai/ai01_lead_scoring/prepare.py
import hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RAW, OUT = HERE / "data" / "raw" / "Leads.csv", HERE / "data" / "processed"

LEAK_OR_UNUSED = ["Tags", "Last Activity", "Last Notable Activity", "Lead Quality", "Lead Profile",
                  "Asymmetrique Activity Index", "Asymmetrique Profile Index", "Asymmetrique Activity Score",
                  "Asymmetrique Profile Score", "Prospect ID", "Country", "City",
                  "How did you hear about X Education"]
CAT = ["Lead Origin", "Lead Source", "Do Not Email", "Do Not Call", "What is your current occupation",
       "What matters most to you in choosing a course", "Specialization", "A free copy of Mastering The Interview",
       "Search", "Newspaper Article", "X Education Forums", "Newspaper", "Digital Advertisement", "Through Recommendations"]
NUM = ["TotalVisits", "Total Time Spent on Website", "Page Views Per Visit"]
ENGAGEMENT = NUM  # ablation 1 bo nhom nay
TARGET, ORDER = "Converted", "Lead Number"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    raw_bytes = RAW.read_bytes()
    df = pd.read_csv(RAW)
    print("Kích thước gốc:", df.shape, "| SHA-256:", hashlib.sha256(raw_bytes).hexdigest())
    missing_cols = [c for c in CAT + NUM + [TARGET, ORDER] if c not in df.columns]
    assert not missing_cols, f"Thiếu cột: {missing_cols}"
    df = df.replace("Select", np.nan)  # Select = chua chon
    df = df.drop(columns=[c for c in LEAK_OR_UNUSED if c in df.columns])
    df = df.drop_duplicates(subset=[ORDER]).dropna(subset=[TARGET])
    df = df.sort_values(ORDER).reset_index(drop=True)  # G0-A2
    df["missing_ratio"] = df[CAT + NUM].isna().mean(axis=1)

    n = len(df)
    cut = lambda p: int(round(p * n))
    df["split"] = "test"
    df.loc[: cut(0.70) - 1, "split"] = "train"
    df.loc[cut(0.70): cut(0.85) - 1, "split"] = "val"
    folds = [(0.55, 0.65), (0.65, 0.75), (0.75, 0.85)]  # 3 rolling fold
    fold_ids = [{"train_end": cut(a), "val_end": cut(b)} for a, b in folds]

    keep = [ORDER, TARGET, "split", "missing_ratio"] + CAT + NUM
    df[keep].to_csv(OUT / "leads_clean.csv", index=False)
    split_ids = {s: df.loc[df.split == s, ORDER].astype(int).tolist() for s in ("train", "val", "test")}
    blob = json.dumps({"split_ids": split_ids, "folds": fold_ids}, sort_keys=True).encode()
    (OUT / "split_ids.json").write_bytes(blob)
    stats = {"rows_after_clean": n,
             "class_balance": df[TARGET].value_counts().to_dict(),
             "per_split": {s: {"rows": int((df.split == s).sum()), "positive": int(df.loc[df.split == s, TARGET].sum())} for s in ("train", "val", "test")},
             "split_sha256": hashlib.sha256(blob).hexdigest(),
             "dropped_columns": LEAK_OR_UNUSED}
    # ty le converted theo 10 khoang lead number
    df["decile"] = pd.qcut(df.index, 10, labels=False)
    stats["conversion_by_lead_number_decile"] = df.groupby("decile")[TARGET].mean().round(3).tolist()
    (OUT / "stats.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False, default=int))
    print(json.dumps(stats, indent=2, ensure_ascii=False, default=int))


if __name__ == "__main__":
    main()
