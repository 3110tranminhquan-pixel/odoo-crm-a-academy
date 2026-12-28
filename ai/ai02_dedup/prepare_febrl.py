# AI-02: chuan bi du lieu Febrl 3 (context, candidate, cap co nhan)
# chay: python ai/ai02_dedup/prepare_febrl.py
import hashlib, json, re
from pathlib import Path
import numpy as np
import pandas as pd
from recordlinkage.datasets import load_febrl3
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
from unidecode import unidecode

OUT = Path(__file__).resolve().parent / "data" / "processed"
SEED, TOP_K, NAME_K, NO_MATCH_RATE = 42, 50, 100, 0.20


def norm(s):
    s = unidecode(str(s or "")).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9@. ]", " ", s)).strip()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    df = load_febrl3().reset_index()
    df["entity_id"] = df["rec_id"].str.extract(r"rec-(\d+)-")[0].astype(int)
    df["is_org"] = df["rec_id"].str.contains("-org")
    df["key_text"] = (df["given_name"].map(norm) + " " + df["surname"].map(norm)).str.strip()

    # chia theo nguoi 70/15/15, 1 nguoi chi nam o 1 tap
    rng = np.random.default_rng(SEED)
    ents = np.array(sorted(df["entity_id"].unique()))
    rng.shuffle(ents)
    n = len(ents); a, b = int(0.70 * n), int(0.85 * n)
    split_of = {e: "train" for e in ents[:a]} | {e: "val" for e in ents[a:b]} | {e: "test" for e in ents[b:]}
    df["split"] = df["entity_id"].map(split_of)

    # val/test: 20% nguoi bo het ban trung (ca khong co trung)
    for sp in ("val", "test"):
        sp_ents = df.loc[(df["split"] == sp), "entity_id"].unique()
        chosen = rng.choice(sp_ents, int(NO_MATCH_RATE * len(sp_ents)), replace=False)
        drop = df["entity_id"].isin(chosen) & ~df["is_org"] & (df["split"] == sp)
        df = df[~drop]
    df = df.reset_index(drop=True)

    # blocking: tfidf 3-gram ho ten (top 100) + khoa phu cung postcode / cung ngay sinh (G0-A8)
    # diem = do giong ho ten + 0.2 neu cung postcode + 0.2 neu cung nam sinh, giu top 50
    pairs, stats = [], {}
    for sp in ("train", "val", "test"):
        part = df[df["split"] == sp].reset_index(drop=True)
        vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 3))
        X = vec.fit_transform(part["key_text"])
        k = min(NAME_K + 1, len(part))
        nn = NearestNeighbors(n_neighbors=k, metric="cosine").fit(X)
        _, idx = nn.kneighbors(X)
        pc = part["postcode"].fillna("").astype(str).str.strip()
        dob = part["date_of_birth"].fillna("").astype(str).str.strip()
        by_pc = {v: g.tolist() for v, g in part.groupby(pc).groups.items() if v}
        by_dob = {v: g.tolist() for v, g in part.groupby(dob).groups.items() if v}
        n_pos = n_neg = 0
        for qi in range(len(part)):
            cand = set(idx[qi]) | set(by_pc.get(pc[qi], [])) | set(by_dob.get(dob[qi], []))
            cand.discard(qi)
            cand = np.array(sorted(cand))
            sim = np.asarray(X[cand] @ X[qi].T.toarray()).ravel()
            score = sim + 0.2 * (pc.values[cand] == pc[qi]) * (pc[qi] != "") \
                + 0.2 * (dob.str[:4].values[cand] == dob[qi][:4]) * (dob[qi] != "")
            for o in np.argsort(-score, kind="stable")[:TOP_K]:
                cj = cand[o]
                label = int(part.at[qi, "entity_id"] == part.at[cj, "entity_id"])
                n_pos += label; n_neg += 1 - label
                pairs.append({"split": sp, "query_id": part.at[qi, "rec_id"], "cand_id": part.at[cj, "rec_id"],
                              "block_score": round(float(score[o]), 6), "label": label})
        q_with_match = part.groupby("entity_id")["rec_id"].transform("count").gt(1).sum()
        stats[sp] = {"records": len(part), "entities": int(part["entity_id"].nunique()),
                     "contexts": len(part), "contexts_with_match": int(q_with_match),
                     "pairs": n_pos + n_neg, "positive_pairs": n_pos,
                     "hard_negative_ratio": round(n_neg / max(1, n_pos + n_neg), 4)}

    pairs_df = pd.DataFrame(pairs)
    for sp in ("train", "val", "test"):
        recs = df[df["split"] == sp].groupby("entity_id").size()
        true_pairs = int((recs * (recs - 1)).sum())
        found = int(pairs_df[(pairs_df.split == sp) & (pairs_df.label == 1)].shape[0])
        stats[sp]["blocking_recall"] = round(found / true_pairs, 4) if true_pairs else None

    df.drop(columns=["key_text"]).to_csv(OUT / "febrl3_records.csv", index=False)
    pairs_df.to_csv(OUT / "febrl3_pairs.csv", index=False)
    split_ids = {sp: sorted(df.loc[df.split == sp, "rec_id"].tolist()) for sp in ("train", "val", "test")}
    blob = json.dumps(split_ids, sort_keys=True).encode()
    (OUT / "split_ids.json").write_bytes(blob)
    stats["split_ids_sha256"] = hashlib.sha256(blob).hexdigest()
    (OUT / "stats.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False))
    print(json.dumps(stats, indent=2, ensure_ascii=False))

    # kiem tra muc san DATA-04
    allc = sum(s["contexts"] for k2, s in stats.items() if isinstance(s, dict))
    assert allc >= 500 and stats["test"]["contexts"] >= 100, "Thiếu context"
    assert len(pairs_df) >= 5000, "Thiếu cặp có nhãn"
    assert all(stats[s]["hard_negative_ratio"] >= 0.30 for s in ("train", "val", "test")), "Thiếu hard negative"
    print("Đạt mức sàn DATA-04.")


if __name__ == "__main__":
    main()
