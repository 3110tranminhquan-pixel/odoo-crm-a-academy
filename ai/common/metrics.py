# metric dung chung cho AI-01, AI-02
import numpy as np
from sklearn.metrics import f1_score, recall_score, average_precision_score, brier_score_loss, roc_auc_score


def ece_score(y_true, prob, n_bins=10):
    y_true = np.asarray(y_true); prob = np.asarray(prob)
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    idx = np.clip(np.digitize(prob, bins[1:-1], right=True), 0, n_bins - 1)
    ece = 0.0
    for b in range(n_bins):
        m = idx == b
        if m.any():
            ece += m.mean() * abs(y_true[m].mean() - prob[m].mean())
    return float(ece)


def classification_report_dict(y_true, prob, threshold=0.5, abstain_conf=None):
    y_true = np.asarray(y_true); prob = np.asarray(prob)
    keep = np.ones(len(prob), dtype=bool)
    if abstain_conf is not None:
        keep = np.maximum(prob, 1 - prob) >= abstain_conf
    y, p = y_true[keep], prob[keep]
    pred = (p >= threshold).astype(int)
    rec = recall_score(y, pred, average=None, labels=[0, 1], zero_division=0)
    return {
        "n": int(len(y)), "coverage": float(keep.mean()),
        "macro_f1": float(f1_score(y, pred, average="macro", zero_division=0)),
        "recall_0": float(rec[0]), "recall_1": float(rec[1]),
        "pr_auc": float(average_precision_score(y, p)) if len(set(y)) > 1 else float("nan"),
        "roc_auc": float(roc_auc_score(y, p)) if len(set(y)) > 1 else float("nan"),
        "brier": float(brier_score_loss(y, p)), "ece": ece_score(y, p),
    }


def bootstrap_ci(metric_fn, n_items, n_boot=1000, seed=42, alpha=0.05):
    # metric_fn nhan mang index
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n_boot):
        idx = rng.integers(0, n_items, n_items)
        try:
            vals.append(metric_fn(idx))
        except ValueError:
            continue
    lo, hi = np.percentile(vals, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(lo), float(hi)


def ndcg_at_k(relevances, k=5):
    rel = np.asarray(relevances[:k], dtype=float)
    if rel.size == 0:
        return 0.0
    dcg = float(np.sum(rel / np.log2(np.arange(2, rel.size + 2))))
    ideal = np.sort(np.asarray(relevances, dtype=float))[::-1][:k]
    idcg = float(np.sum(ideal / np.log2(np.arange(2, ideal.size + 2))))
    return dcg / idcg if idcg > 0 else 0.0


def ranking_report(contexts, k=5):
    # context khong co dap an dung thi bo qua
    ndcg, rec, mrr = [], [], []
    for rels in contexts:
        total = sum(rels)
        if total == 0:
            continue
        ndcg.append(ndcg_at_k(rels, k))
        rec.append(sum(rels[:k]) / total)
        first = next((i for i, r in enumerate(rels) if r), None)
        mrr.append(1.0 / (first + 1) if first is not None else 0.0)
    return {"n_contexts": len(ndcg), f"ndcg@{k}": float(np.mean(ndcg)),
            f"recall@{k}": float(np.mean(rec)), "mrr": float(np.mean(mrr))}
