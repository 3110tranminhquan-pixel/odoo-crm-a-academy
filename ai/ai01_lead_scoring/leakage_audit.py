# AI-01: kiem tra ro ri nhan tren tap train
# moi cot: cay quyet dinh 1 feature (depth 3), ROC-AUC 5-fold; AUC > 0.85 -> nghi ro ri
# chay: python ai/ai01_lead_scoring/leakage_audit.py
import json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import TargetEncoder
from sklearn.tree import DecisionTreeClassifier

from prepare import CAT, NUM, LEAK_OR_UNUSED, TARGET, ORDER, RAW

HERE = Path(__file__).resolve().parent
LIMIT = 0.85


def auc_one(x, y, is_cat):
    x = x.to_frame()
    if is_cat:
        pre = [("imp", SimpleImputer(strategy="constant", fill_value="missing")), ("te", TargetEncoder(random_state=42))]
    else:
        pre = [("imp", SimpleImputer(strategy="median"))]
    m = Pipeline(pre + [("tree", DecisionTreeClassifier(max_depth=3, random_state=42))])
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    return float(cross_val_score(m, x, y, cv=cv, scoring="roc_auc").mean())


def main():
    raw = pd.read_csv(RAW).replace("Select", np.nan)
    ids = json.loads((HERE / "data" / "processed" / "split_ids.json").read_text())["split_ids"]["train"]
    tr = raw[raw[ORDER].isin(ids)].copy()
    tr["missing_ratio"] = tr[CAT + NUM].isna().mean(axis=1)
    y = tr[TARGET].values

    rows = []
    for col in CAT + NUM + ["missing_ratio"]:
        rows.append({"cot": col, "nhom": "dang dung", "auc": auc_one(tr[col], y, col in CAT)})
    for col in LEAK_OR_UNUSED:
        if col in ("Prospect ID",):
            continue
        is_cat = tr[col].dtype == object
        rows.append({"cot": col, "nhom": "da loai", "auc": auc_one(tr[col], y, is_cat)})
    rows.append({"cot": ORDER, "nhom": "chi de sap xep", "auc": auc_one(tr[ORDER], y, False)})

    res = pd.DataFrame(rows).sort_values("auc", ascending=False)
    res["thieu_%"] = [round(100 * tr[c].isna().mean(), 1) for c in res["cot"]]
    res["canh_bao"] = np.where(res["auc"] > LIMIT, "NGHI RO RI", "")
    pd.set_option("display.width", 160)
    print(f"train: {len(tr)} dong, ty le Converted = {y.mean():.3f}")
    print(res.round(3).to_string(index=False))
    out = HERE / "runs"; out.mkdir(exist_ok=True)
    res.round(4).to_csv(out / "leakage_audit.csv", index=False)
    bad = res[(res.nhom == "dang dung") & (res.auc > LIMIT)]
    print("\nCot dang dung bi nghi ro ri:", ", ".join(bad.cot) if len(bad) else "khong co")


if __name__ == "__main__":
    main()
