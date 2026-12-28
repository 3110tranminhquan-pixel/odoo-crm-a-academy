# AI-02: dac trung so khop cho tung cap ho so
# khong dung soc_sec_id cua Febrl vi lead Odoo khong co truong tuong duong (G0-A7)
import re
import numpy as np
import pandas as pd
import jellyfish
from rapidfuzz.distance import Levenshtein
from unidecode import unidecode

FEATURES = ["given_jw", "surname_jw", "swap_jw", "fullname_lev", "addr_lev", "suburb_jw",
            "postcode_eq", "state_eq", "dob_eq", "dob_year_eq", "dob_swap_eq",
            "email_eq", "phone_eq", "missing_count"]


def blank(x):
    return x is None or x != x or str(x).strip() == ""


def norm(s):
    s = unidecode("" if blank(s) else str(s)).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9@. ]", " ", s)).strip()


def raw_lower(s):
    return "" if blank(s) else re.sub(r"\s+", " ", str(s).lower()).strip()


def phone9(s):
    return "" if blank(s) else re.sub(r"\D", "", str(s))[-9:]


def jw(a, b):
    return jellyfish.jaro_winkler_similarity(a, b) if a and b else np.nan


def lev(a, b):
    return Levenshtein.normalized_similarity(a, b) if a and b else np.nan


def eq(a, b):
    return float(a == b) if a and b else np.nan


def pair_features(q, c, use_vn_norm=True):
    # use_vn_norm=False: ablation 1, khong bo dau / khong chuan hoa
    f = norm if use_vn_norm else raw_lower
    gq, gc, sq, sc = f(q.get("given_name")), f(c.get("given_name")), f(q.get("surname")), f(c.get("surname"))
    dq, dc = f(q.get("date_of_birth")), f(c.get("date_of_birth"))
    out = {
        "given_jw": jw(gq, gc), "surname_jw": jw(sq, sc),
        "swap_jw": np.mean([jw(gq, sc), jw(sq, gc)]) if gq and sq and gc and sc else np.nan,
        "fullname_lev": lev(f"{gq} {sq}".strip(), f"{gc} {sc}".strip()),
        "addr_lev": lev(f(q.get("address_1")), f(c.get("address_1"))),
        "suburb_jw": jw(f(q.get("suburb")), f(c.get("suburb"))),
        "postcode_eq": eq(f(q.get("postcode")), f(c.get("postcode"))),
        "state_eq": eq(f(q.get("state")), f(c.get("state"))),
        "dob_eq": eq(dq, dc),
        "dob_year_eq": eq(dq[:4], dc[:4]) if len(dq) >= 4 and len(dc) >= 4 else np.nan,
        "dob_swap_eq": float(dq[:4] == dc[:4] and dq[4:6] == dc[6:8] and dq[6:8] == dc[4:6]) if len(dq) == 8 and len(dc) == 8 else np.nan,
        "email_eq": eq(f(q.get("email")), f(c.get("email"))),
        "phone_eq": eq(phone9(q.get("phone")), phone9(c.get("phone"))),
    }
    out["missing_count"] = float(sum(1 for v in out.values() if v != v))
    return out


def build_matrix(pairs, records, use_vn_norm=True):
    rec = records.set_index("rec_id").to_dict("index")
    rows = [pair_features(rec[q], rec[c], use_vn_norm) for q, c in zip(pairs["query_id"], pairs["cand_id"])]
    # thieu -> -1 (Febrl khong co email/SDT, de NaN ca cot thi HGB bao loi)
    return pd.DataFrame(rows, columns=FEATURES).fillna(-1.0)
