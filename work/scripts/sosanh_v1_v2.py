# Chặng 3 · So prompt v1 với v2
#   py work/scripts/sosanh_v1_v2.py <thu_muc_mau>
# (1) phiếu 30 tin: nửa đầu (1-15) và nửa sau (16-30) so với nhãn chốt
# (2) phép đo khách quan: tin trong mẫu 300 trùng nguyên văn câu gợi ý slide -> phải là bam_nut
# (3) mẫu 300: bao nhiêu tin đổi nhãn A giữa v1 và v2
import sys, glob, pandas as pd

d = sys.argv[1]
doc = lambda v: pd.concat([pd.read_csv(f, dtype=str) for f in sorted(glob.glob(f"{d}/out_{v}_[0-9]*.csv"))])
h = pd.read_csv("work/3-labeling/hand-labels.csv", dtype=str)
h["stt"] = h.stt.astype(int); h["chot"] = h.nhan_chot.str.strip()

print("(1) Phiếu 30 tin so với nhãn chốt")
for v in ["v1", "v2"]:
    p = pd.read_csv(f"{d}/out_{v}_phieu.csv", dtype=str)[["ma_tin", "nhan_A"]]
    x = h.merge(p, on="ma_tin"); x["k"] = x.chot == x.nhan_A
    print(f"  {v}: tổng {x.k.sum()}/30 · nửa đầu {x[x.stt <= 15].k.sum()}/15 · nửa sau {x[x.stt > 15].k.sum()}/15"
          f" · sai: {x[~x.k][['stt','ma_tin','chot','nhan_A']].values.tolist()}")
    if v == "v2":
        print("  Bảng nhầm lẫn v2 (hàng = chốt, cột = model):")
        print(pd.crosstab(x.chot, x.nhan_A).to_string())

goi = set(l.strip() for l in open("work/3-labeling/cau_goi_y_slide.txt", encoding="utf-8") if l.strip())
c = pd.read_csv("data/05_tutor_chat.csv")[["ma_tin", "cau_hoc_vien_viet"]]
m = pd.read_csv("work/3-labeling/mau300_ma_tin.csv").merge(c, on="ma_tin")
trung = set(m[m.cau_hoc_vien_viet.str.strip().str.strip('"').str.strip().isin(goi)].ma_tin)
print(f"\n(2) {len(trung)} tin trong mẫu 300 trùng nguyên văn câu gợi ý slide (đáp án khách quan: bam_nut)")
A = {}
for v in ["v1", "v2"]:
    o = doc(v); A[v] = o.set_index("ma_tin").nhan_A
    t = o[o.ma_tin.isin(trung)]
    print(f"  {v}: gắn bam_nut {(t.nhan_A == 'bam_nut').sum()}/{len(trung)}")
    print(f"      bam_nut trên tin KHÔNG trùng và không phải câu tự điền: "
          f"{((o.nhan_A == 'bam_nut') & ~o.ma_tin.isin(trung)).sum()} (gồm 73 câu tự điền)")

doi = (A["v1"] != A["v2"].reindex(A["v1"].index))
print(f"\n(3) Mẫu 300: {doi.sum()} tin đổi nhãn A giữa v1 và v2")
print(pd.crosstab(A["v1"][doi].rename("v1"), A["v2"].reindex(A["v1"].index)[doi].rename("v2")).to_string())
