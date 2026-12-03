# Chặng 3 · Gộp nhãn model và đo độ khớp
#   py work/scripts/dokhop_chang3.py <thu_muc_mau> [v1|v2]
# - Gộp out_<v>_1..k.csv -> work/3-labeling/labels.csv (chỉ mã tin và nhãn, không có chữ người học)
# - out_<v>_phieu.csv -> work/3-labeling/labels_phieu_<v>.csv
# - Nếu work/3-labeling/hand-labels.csv đã có nhãn: in độ khớp người-người, model-nhãn chốt,
#   bảng nhầm lẫn, độ khớp theo từng nửa phiếu (tin 1-15 để sửa prompt, 16-30 để đo lại)
import sys, glob, pandas as pd

d = sys.argv[1]; v = sys.argv[2] if len(sys.argv) > 2 else "v1"
A = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
B = ["hieu_khai_niem", "giai_thich_lai", "kiem_tra_cach_hieu", "lam_bai", "dinh_huong_hoc",
     "kien_thuc_mo_rong", "khong_ap_dung", "khac"]   # bộ nhãn B của Người 1 (codebook-B.md)

def doc(f):
    x = pd.read_csv(f, dtype=str).apply(lambda s: s.str.strip())
    sai = x[~x.nhan_A.isin(A) | ~x.nhan_B.isin(B)]
    if len(sai): print("!! nhãn ngoài bộ trong", f, sai[["ma_tin", "nhan_A", "nhan_B"]].to_dict("records"))
    return x

lo = sorted(f for f in glob.glob(f"{d}/out_{v}_*.csv") if not f.endswith("phieu.csv"))
if lo:
    m = pd.concat([doc(f) for f in lo]).drop_duplicates("ma_tin")
    goc = pd.read_csv("work/3-labeling/mau300_ma_tin.csv").ma_tin
    thieu = set(goc) - set(m.ma_tin)
    print(f"mẫu 300: model gắn {len(m)} tin; thiếu {len(thieu)} {sorted(thieu)[:10]}")
    if v == "v1":
        m.to_csv("work/3-labeling/labels.csv", index=False)
    n = len(m)
    print("\nPhân bố nhãn A:"); print((m.nhan_A.value_counts().reindex(A, fill_value=0).to_frame("so").assign(pct=lambda t: (100 * t.so / n).round(1))).to_string())
    print("\nPhân bố nhãn B:"); print((m.nhan_B.value_counts().reindex(B, fill_value=0).to_frame("so").assign(pct=lambda t: (100 * t.so / n).round(1))).to_string())

p = doc(f"{d}/out_{v}_phieu.csv")
p.to_csv(f"work/3-labeling/labels_phieu_{v}.csv", index=False)

h = pd.read_csv("work/3-labeling/hand-labels.csv", dtype=str)
if h.nhan_chot.notna().sum() == 0:
    print("\nPhiếu gắn tay chưa có nhan_chot: chưa đo độ khớp được.")
    sys.exit()

if h.nhan_nguoi_1.notna().all() and h.nhan_nguoi_2.notna().all():
    k = (h.nhan_nguoi_1.str.strip() == h.nhan_nguoi_2.str.strip()).sum()
    print(f"\nNgười 1 với người 2: {k}/30 = {100 * k / 30:.1f}%")

x = h.merge(p[["ma_tin", "nhan_A"]], on="ma_tin")
x["chot"] = x.nhan_chot.str.strip(); x["khop"] = x.chot == x.nhan_A
x["stt"] = x.stt.astype(int)
print(f"Model ({v}) với nhãn chốt: {x.khop.sum()}/{len(x)} = {100 * x.khop.mean():.1f}%")
print(f"  nửa đầu (tin 1-15, dùng để sửa prompt): {x[x.stt <= 15].khop.sum()}/15")
print(f"  nửa sau (tin 16-30, dùng để đo lại):    {x[x.stt > 15].khop.sum()}/15")
print("\nBảng nhầm lẫn (hàng = nhãn chốt, cột = model):")
print(pd.crosstab(x.chot, x.nhan_A).reindex(index=A, columns=A, fill_value=0).to_string())
print("\nĐộ khớp theo từng nhãn chốt:")
print(x.groupby("chot").khop.agg(["sum", "count"]).to_string())
print("\nTin model gắn khác nhãn chốt:")
print(x[~x.khop][["stt", "ma_tin", "chot", "nhan_A"]].merge(p[["ma_tin", "ly_do_ngan"]]).to_string(index=False))
