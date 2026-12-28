# AI-02: tao cap co nhan tu du lieu Viet gia lap
# moi ban ghi: tat ca ban ghi cung nguoi (duong) + toi da 20 ban ghi khac nguoi giong ten / chung email / chung SDT / chung cong ty (hard negative)
# chia theo group_id 85/15 de nguoi than, dong nghiep, nguoi trung ten nam cung tap voi ban goc
import random
from pathlib import Path
import pandas as pd
from features import norm, phone9

P = Path(__file__).resolve().parent / "data" / "processed"


def main(seed=2026):
    vn = pd.read_csv(P / "vn_synthetic.csv", dtype=str)
    vn["blk"] = vn["surname"].map(norm)
    vn["em"] = vn["email"].map(norm)
    vn["dom"] = vn["em"].str.split("@").str[1].where(~vn["em"].str.endswith("example.com"), "")
    vn["ph"] = vn["phone"].map(phone9)
    rng = random.Random(seed)
    groups = sorted(vn["group_id"].unique(), key=int); rng.shuffle(groups)
    cut = int(0.85 * len(groups))
    split = {g: ("train" if i < cut else "stress") for i, g in enumerate(groups)}
    vn["split"] = vn["group_id"].map(split)
    rows = []
    for sp, part in vn.groupby("split"):
        index = {}
        for key in ("blk", "em", "dom", "ph"):
            for v, g in part.groupby(key).groups.items():
                if v:
                    index[(key, v)] = list(g)
        for i, r in part.iterrows():
            same = part.index[(part.entity_id == r.entity_id) & (part.index != i)].tolist()
            pool = set()
            for key in ("blk", "em", "dom", "ph"):
                pool |= set(index.get((key, r[key]), []))
            pool = sorted(j for j in pool if part.at[j, "entity_id"] != r.entity_id)
            neg = rng.sample(pool, min(20, len(pool)))
            for j in same + neg:
                rows.append({"split": sp, "query_id": r.rec_id, "cand_id": part.at[j, "rec_id"], "label": int(j in same),
                             "query_ops": r.ops, "cand_ops": part.at[j, "ops"]})
    pairs = pd.DataFrame(rows)
    pairs.to_csv(P / "vn_pairs.csv", index=False)
    vn.drop(columns=["blk", "em", "dom", "ph"]).to_csv(P / "vn_synthetic.csv", index=False)
    print(vn.groupby("split").agg(ban_ghi=("rec_id", "count"), nguoi=("entity_id", "nunique")).to_string())
    print(pairs.groupby("split").label.agg(cap="count", duong="sum").to_string())
    neg = pairs[pairs.label == 0]
    print("cap am theo loai ban ghi:", neg.cand_ops.where(neg.cand_ops.isin(["shared_email", "namesake", "same_company"]), "khac ten giong").value_counts().to_dict())


if __name__ == "__main__":
    main()
