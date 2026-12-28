# AI-02: sinh du lieu ten Viet gia lap
# chi dung train bo sung + stress test, khong tinh metric chinh (protocol 2.2)
# chay: python ai/ai02_dedup/gen_vn_synthetic.py --entities 1500
import argparse, random
from pathlib import Path
import pandas as pd
from unidecode import unidecode

HO = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương", "Lý"]
DEM = ["Văn", "Thị", "Minh", "Ngọc", "Hoàng", "Gia", "Thanh", "Quốc", "Hữu", "Đức", "Thu", "Anh", "Tấn", "Nhật", "Duy", "Bảo"]
TEN = ["An", "Bình", "Châu", "Dũng", "Giang", "Hà", "Hải", "Hùng", "Khánh", "Linh", "Mai", "Nam", "Ngân", "Phúc",
       "Quân", "Quỳnh", "Sơn", "Tâm", "Thảo", "Trang", "Tú", "Vy", "Yến", "Huy", "Long", "Nhi"]
QUAN = ["Quận 1", "Quận 3", "Bình Thạnh", "Gò Vấp", "Thủ Đức", "Tân Bình", "Phú Nhuận", "Quận 7"]
DUONG = ["Lê Lợi", "Nguyễn Huệ", "Điện Biên Phủ", "Võ Văn Ngân", "Phan Đăng Lưu", "Cách Mạng Tháng 8", "Hoàng Văn Thụ"]
CONG_TY = ["fpt.com.vn", "vng.com.vn", "tiki.vn", "momo.vn", "vietcombank.com.vn", "thegioididong.com", "shopee.vn", "viettel.com.vn"]
OPS = ["no_accent", "case", "typo", "swap", "new_phone", "phone_fmt", "drop_email", "drop_addr"]


def phone(rng):
    return "09" + "".join(str(rng.randint(0, 9)) for _ in range(8))


def email_of(ho, ten, rng, domain="example.com"):
    return f"{unidecode(ten + '.' + ho).lower().replace(' ', '')}{rng.randint(1, 999)}@{domain}"


def typo(s, rng):
    if len(s) < 4:
        return s
    i = rng.randint(1, len(s) - 2)
    return s[:i] + s[i + 1] + s[i] + s[i + 2:]


def make_dup(r, rng):
    # ban trung cua cung 1 nguoi, sai khac 1-3 kieu
    d = dict(r)
    ops = rng.sample(OPS, k=rng.randint(1, 3))
    if "no_accent" in ops:
        d["given_name"], d["surname"] = unidecode(d["given_name"]), unidecode(d["surname"])
    if "case" in ops:
        d["given_name"], d["surname"] = d["given_name"].upper(), d["surname"].lower()
        d["email"] = d["email"].upper() if d["email"] else d["email"]
    if "typo" in ops:
        d["given_name"] = typo(d["given_name"], rng)
    if "swap" in ops:  # nhap nguoc: ten vao o ho va nguoc lai
        d["given_name"], d["surname"] = d["surname"], d["given_name"]
    if "new_phone" in ops:
        d["phone"] = phone(rng)
    if "phone_fmt" in ops and d["phone"] and not d["phone"].startswith("+84"):
        d["phone"] = "+84 " + d["phone"][1:4] + " " + d["phone"][4:7] + " " + d["phone"][7:]
    if "drop_email" in ops:
        d["email"] = None
    if "drop_addr" in ops:
        d["address_1"], d["suburb"] = None, None
    d["ops"] = ",".join(ops)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entities", type=int, default=1500)
    ap.add_argument("--seed", type=int, default=2026)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    rows = []
    for e in range(args.entities):
        ho, dem, ten = rng.choice(HO), rng.choice(DEM), rng.choice(TEN)
        has_addr = rng.random() < 0.5  # lead CRM hay thieu dia chi
        work = rng.random() < 0.2      # dung email cong ty
        base = {"rec_id": f"vn-{e}-org", "group_id": e, "entity_id": 100000 + e, "given_name": f"{ho} {dem}", "surname": ten,
                "email": email_of(ho, ten, rng, rng.choice(CONG_TY) if work else "example.com") if rng.random() < 0.9 else None,
                "phone": phone(rng) if rng.random() < 0.9 else None,
                "address_1": f"{rng.randint(1, 300)} {rng.choice(DUONG)}" if has_addr else None,
                "suburb": rng.choice(QUAN) if has_addr else None, "ops": "org"}
        rows.append(base)
        for k in range(rng.choice([0, 1, 1, 2])):
            dup = make_dup(base, rng); dup["rec_id"] = f"vn-{e}-dup-{k}"; rows.append(dup)
        if base["email"] and rng.random() < 0.15:  # nguoi KHAC trong gia dinh dung chung email
            sib = dict(base, rec_id=f"vn-{e}-sib", entity_id=200000 + e, ops="shared_email",
                       given_name=f"{ho} {rng.choice(DEM)}", surname=rng.choice([t for t in TEN if t != ten]), phone=phone(rng))
            rows.append(sib)
        if rng.random() < 0.10:  # trung ho ten nhung KHAC nguoi
            rows.append({"rec_id": f"vn-{e}-namesake", "group_id": e, "entity_id": 300000 + e,
                         "given_name": base["given_name"], "surname": ten, "email": email_of(ho, ten, rng), "phone": phone(rng),
                         "address_1": f"{rng.randint(1, 300)} {rng.choice(DUONG)}", "suburb": rng.choice(QUAN), "ops": "namesake"})
        if work and base["email"] and rng.random() < 0.3:  # dong nghiep cung cong ty, khac nguoi
            h2, t2 = rng.choice(HO), rng.choice(TEN)
            rows.append({"rec_id": f"vn-{e}-colleague", "group_id": e, "entity_id": 400000 + e,
                         "given_name": f"{h2} {rng.choice(DEM)}", "surname": t2,
                         "email": email_of(h2, t2, rng, base["email"].split("@")[1]), "phone": phone(rng),
                         "address_1": base["address_1"], "suburb": base["suburb"], "ops": "same_company"})
    out = Path(__file__).resolve().parent / "data" / "processed"
    out.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    df.to_csv(out / "vn_synthetic.csv", index=False)
    print(len(df), "ban ghi,", args.entities, "nhom goc,", df.entity_id.nunique(), "nguoi khac nhau")
    print(df.ops.str.split(",").explode().value_counts().to_string())


if __name__ == "__main__":
    main()
