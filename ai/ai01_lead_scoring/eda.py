# AI-01: EDA, chay sau prepare.py
# hinh 2, 3 chi dung tap train
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
RAW = HERE / "data" / "raw" / "Leads.csv"
CLEAN = HERE / "data" / "processed" / "leads_clean.csv"
IMG = HERE.parents[1] / "docs" / "ai" / "img"


def fig_conversion_by_lead_number(clean):
    df = clean.sort_values("Lead Number").reset_index(drop=True)
    df["decile"] = pd.qcut(np.arange(len(df)), 10, labels=False) + 1
    rate = df.groupby("decile")["Converted"].mean()
    overall = df["Converted"].mean()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(rate.index, rate.values * 100, marker="o", color="#1f6fb2")
    ax.axhline(overall * 100, ls="--", color="grey", label=f"Toàn bộ: {overall:.1%}")
    ax.axvspan(7.5, 9.0, color="#f2c14e", alpha=0.25, label="Val (15%)")
    ax.axvspan(9.0, 10.5, color="#e4572e", alpha=0.15, label="Test (15%)")
    ax.set_xticks(range(1, 11))
    ax.set_xlabel("Khoảng Lead Number (1 = cũ nhất, 10 = mới nhất)")
    ax.set_ylabel("Tỷ lệ Converted (%)")
    ax.set_title("AI-01: Tỷ lệ chuyển đổi theo khoảng Lead Number")
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(IMG / "ai01_conversion_by_lead_number.png", dpi=150)
    plt.close(fig)
    return rate


def fig_missing(raw, train_ids):
    tr = raw[raw["Lead Number"].isin(train_ids)].replace("Select", np.nan)
    miss = (tr.isna().mean() * 100).sort_values()
    miss = miss[miss > 0]
    fig, ax = plt.subplots(figsize=(8, 7))
    ax.barh(miss.index, miss.values, color="#7a8fa6")
    for y, v in enumerate(miss.values):
        ax.text(v + 0.5, y, f"{v:.1f}%", va="center", fontsize=8)
    ax.set_xlabel("% thiếu trên tập train (tính cả giá trị 'Select')")
    ax.set_title("AI-01: Tỷ lệ dữ liệu thiếu theo cột (tập train)")
    ax.set_xlim(0, 100)
    fig.tight_layout()
    fig.savefig(IMG / "ai01_missing.png", dpi=150)
    plt.close(fig)
    return miss


def fig_target_by_source(clean):
    tr = clean[clean["split"] == "train"]
    g = tr.groupby("Lead Source")["Converted"].agg(["mean", "size"])
    g = g.sort_values("size", ascending=False).head(10).sort_values("mean")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(g.index, g["mean"] * 100, color="#2a9d8f")
    for y, (m, n) in enumerate(zip(g["mean"], g["size"])):
        ax.text(m * 100 + 1, y, f"{m:.0%} (n={n})", va="center", fontsize=8)
    ax.set_xlabel("Tỷ lệ Converted (%) – tập train")
    ax.set_title("AI-01: Tỷ lệ chuyển đổi theo Lead Source (10 nguồn nhiều lead nhất)")
    ax.set_xlim(0, 110)
    fig.tight_layout()
    fig.savefig(IMG / "ai01_target_by_source.png", dpi=150)
    plt.close(fig)
    return g


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    clean = pd.read_csv(CLEAN)
    raw = pd.read_csv(RAW)
    train_ids = set(clean.loc[clean["split"] == "train", "Lead Number"])

    rate = fig_conversion_by_lead_number(clean)
    print("Tỷ lệ Converted theo 10 khoảng Lead Number:", [round(float(x), 3) for x in rate.values])
    print(f"  Thấp nhất {rate.min():.1%}, cao nhất {rate.max():.1%}, chênh {rate.max() - rate.min():.1%}")

    miss = fig_missing(raw, train_ids)
    print("Cột thiếu > 30% trên train:")
    for c, v in miss[miss > 30].sort_values(ascending=False).items():
        print(f"  {c}: {v:.1f}%")

    src = fig_target_by_source(clean)
    print("Tỷ lệ theo Lead Source (train, top 10 theo số lead):")
    for s, row in src.sort_values("mean", ascending=False).iterrows():
        print(f"  {s}: {row['mean']:.1%} (n={int(row['size'])})")
    print("Đã lưu 3 hình vào", IMG)


if __name__ == "__main__":
    main()
