# AI-01: baseline, model de xuat, ablation
# val:   python ai/ai01_lead_scoring/train_eval.py --stage val
# fold:  python ai/ai01_lead_scoring/train_eval.py --stage val --folds
# test (chi 1 lan, sau khi khoa cau hinh): python ai/ai01_lead_scoring/train_eval.py --stage test --models all
import argparse, json, sys, warnings
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.naive_bayes import CategoricalNB
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, KBinsDiscretizer, OneHotEncoder, OrdinalEncoder, StandardScaler

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "common"))
from metrics import classification_report_dict, bootstrap_ci  # noqa: E402
from prepare import CAT, NUM, ENGAGEMENT, TARGET  # noqa: E402

SEEDS = [13, 42, 2026]
warnings.filterwarnings("ignore", message="Bins whose width")  # TotalVisits nhieu so 0, bin trung bi bo
C_GRID = [0.1, 1.0, 10.0]
RUNS = {
    "B1_naive_bayes": dict(kind="nb", eng=True, cal=False),
    "B2_logistic": dict(kind="lr", eng=True, cal=False),
    "PROPOSED_hgb_calibrated": dict(kind="hgb", eng=True, cal=True),
    "A1_no_engagement": dict(kind="hgb", eng=False, cal=True),
    "A2_no_calibration": dict(kind="hgb", eng=True, cal=False),
}
BASELINES = ["B1_naive_bayes", "B2_logistic"]


def make_model(kind, num, seed=42, params=None):
    params = params or {}
    cat_imp = SimpleImputer(strategy="constant", fill_value="missing")
    if kind == "nb":  # giong Predictive Lead Scoring cua Odoo
        pre = ColumnTransformer([
            ("cat", Pipeline([("imp", cat_imp), ("enc", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1, min_frequency=10))]), CAT),
            ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                              ("bin", KBinsDiscretizer(n_bins=5, encode="ordinal", strategy="quantile"))]), num)])
        shift = FunctionTransformer(lambda x: np.asarray(x) + 1)  # CategoricalNB can so >= 0
        return Pipeline([("pre", pre), ("shift", shift), ("clf", CategoricalNB(min_categories=60))])
    if kind == "lr":
        pre = ColumnTransformer([
            ("cat", Pipeline([("imp", cat_imp), ("oh", OneHotEncoder(handle_unknown="ignore", min_frequency=10))]), CAT),
            ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num + ["missing_ratio"])])
        return Pipeline([("pre", pre), ("clf", LogisticRegression(C=params.get("C", 1.0), max_iter=2000))])
    pre = ColumnTransformer([
        ("cat", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1, encoded_missing_value=-1, min_frequency=10), CAT),
        ("num", "passthrough", num + ["missing_ratio"])])
    clf = HistGradientBoostingClassifier(random_state=seed, categorical_features=list(range(len(CAT))),
                                         learning_rate=params.get("learning_rate", 0.1), max_depth=params.get("max_depth"),
                                         max_iter=params.get("max_iter", 200), l2_regularization=params.get("l2", 0.0))
    return Pipeline([("pre", pre), ("clf", clf)])


def fit_predict(run, tr, ev, seed, params):
    # calibration hoc bang CV 5-fold ben trong phan train (protocol 1.4), khong hoc rieng tren val
    num = NUM if run["eng"] else [c for c in NUM if c not in ENGAGEMENT]
    cols = CAT + num + ["missing_ratio"]
    base = make_model(run["kind"], num, seed, params)
    if run["cal"]:
        m = CalibratedClassifierCV(base, method="isotonic", cv=5).fit(tr[cols], tr[TARGET])
    else:
        m = base.fit(tr[cols], tr[TARGET])
    return m.predict_proba(ev[cols])[:, 1]


def best_threshold(y, p):
    grid = np.linspace(0.2, 0.8, 61)
    return float(grid[np.argmax([f1_score(y, (p >= t).astype(int), average="macro") for t in grid])])


def report(y, p, thr, n_boot=1000):
    rep = classification_report_dict(y, p, threshold=thr)
    rep["macro_f1_ci95"] = bootstrap_ci(lambda i: classification_report_dict(y[i], p[i], thr)["macro_f1"], len(y), n_boot=n_boot)
    rep["threshold"] = thr
    return rep


def rolling(df, name, params):
    # 3 rolling-origin fold tren 0-85% (G0-A4)
    blob = json.loads((HERE / "data" / "processed" / "split_ids.json").read_text())
    dev = df[df.split != "test"].reset_index(drop=True)
    out = []
    for f in blob["folds"]:
        tr, va = dev.iloc[: f["train_end"]], dev.iloc[f["train_end"]: f["val_end"]]
        p = fit_predict(RUNS[name], tr, va, 42, params)
        y = va[TARGET].values
        thr = best_threshold(y, p)
        r = classification_report_dict(y, p, threshold=thr)
        out.append({"train_rows": len(tr), "val_rows": len(va), "pos_rate": float(y.mean()), "threshold": thr,
                    "macro_f1": r["macro_f1"], "pr_auc": r["pr_auc"], "ece": r["ece"]})
    f1s = [o["macro_f1"] for o in out]
    return {"folds": out, "macro_f1_mean": float(np.mean(f1s)), "macro_f1_std": float(np.std(f1s)),
            "ece_mean": float(np.mean([o["ece"] for o in out]))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["val", "test"], default="val")
    ap.add_argument("--models", choices=["baselines", "all"], default="baselines")
    ap.add_argument("--folds", action="store_true", help="3 rolling fold + chon C cho Logistic")
    args = ap.parse_args()
    df = pd.read_csv(HERE / "data" / "processed" / "leads_clean.csv")
    tr, va, te = (df[df.split == s] for s in ("train", "val", "test"))
    out = HERE / "runs"; out.mkdir(exist_ok=True)
    cfg_path = out / "best_config.json"
    cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {"B2_logistic": {"C": 1.0}}

    if args.folds:
        res = {"B1_naive_bayes": rolling(df, "B1_naive_bayes", {})}
        tune = {}
        for c in C_GRID:
            tune[str(c)] = rolling(df, "B2_logistic", {"C": c})
            print(f"B2 C={c:<5} macro-F1 3 fold = {tune[str(c)]['macro_f1_mean']:.4f} ± {tune[str(c)]['macro_f1_std']:.4f}")
        best_c = max(C_GRID, key=lambda c: tune[str(c)]["macro_f1_mean"])
        res["B2_logistic"] = tune[str(best_c)]
        res["B2_tuning_C"] = {c: v["macro_f1_mean"] for c, v in tune.items()}
        cfg["B2_logistic"] = {"C": best_c}
        cfg_path.write_text(json.dumps(cfg, indent=2))
        for k in BASELINES:
            print(f"{k:16s} 3 fold: macro-F1 {res[k]['macro_f1_mean']:.4f} ± {res[k]['macro_f1_std']:.4f} | ECE TB {res[k]['ece_mean']:.4f}")
        print("C tot nhat cho Logistic:", best_c)
        (out / "results_folds.json").write_text(json.dumps(res, indent=2))
        return

    names = BASELINES if args.models == "baselines" else list(RUNS)
    results = {}
    for name in names:
        run, params = RUNS[name], cfg.get(name, {})
        per_seed = []
        for seed in (SEEDS if run["kind"] == "hgb" else [42]):
            p_va = fit_predict(run, tr, va, seed, params)
            thr = best_threshold(va[TARGET].values, p_va)  # nguong luon chon tren val
            if args.stage == "val":
                y, p = va[TARGET].values, p_va
            else:  # test: fit lai tren train + val cung cach, giu nguong tu val
                y, p = te[TARGET].values, fit_predict(run, pd.concat([tr, va]), te, seed, params)
            per_seed.append(report(y, p, thr))
        results[name] = {"params": params, "seeds": per_seed,
                         "macro_f1_mean": float(np.mean([s["macro_f1"] for s in per_seed])),
                         "macro_f1_std": float(np.std([s["macro_f1"] for s in per_seed]))}
        s0 = per_seed[0]
        print(f"{name:24s} macro-F1={results[name]['macro_f1_mean']:.4f} CI95=({s0['macro_f1_ci95'][0]:.3f}, {s0['macro_f1_ci95'][1]:.3f}) "
              f"rec0={s0['recall_0']:.3f} rec1={s0['recall_1']:.3f} PR-AUC={s0['pr_auc']:.4f} ROC-AUC={s0['roc_auc']:.4f} "
              f"Brier={s0['brier']:.4f} ECE={s0['ece']:.4f} thr={s0['threshold']:.2f}")
    (out / f"results_{args.stage}.json").write_text(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
