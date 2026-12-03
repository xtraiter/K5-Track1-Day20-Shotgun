# Chặng 4 · Phân nhóm người dùng (chỉ số đếm hành vi, không cần nhãn)
#   py work/scripts/phan_nhom.py            -> in phân bố, bảng nhóm, ghi work/dashboard/phan_nhom.json
# Luật dùng lại từ Chặng 2: lọc dev, labcoach-k3 (N1); người hoạt động = có video/tin AI/sổ từ 07/10 (N2);
# xem hết = phần đã phát (gộp đoạn trùng) >= 80% độ dài (N3); quay lại = số ngày có hành vi học (N5).
import json, sys, pandas as pd

l = pd.read_csv("data/01_learners.csv")
giu = set(l[~l.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv)
nhom_lop = l.set_index("ma_hv").nhom_lop
T0, RA_MAT = pd.Timestamp("2026-10-07"), pd.Timestamp("2026-11-17")

def doc(f):
    d = pd.read_csv("data/" + f, parse_dates=["thoi_diem_vn"])
    return d[d.ma_hv.isin(giu) & (d.thoi_diem_vn >= T0)]
e, c, n = doc("04_video_events.csv"), doc("05_tutor_chat.csv"), doc("08_notebook_events.csv")
v = pd.read_csv("data/03_videos.csv")
nb = pd.read_csv("data/07_notebook_entries.csv"); nb = nb[nb.ma_hv.isin(giu)]
HD = sorted(set(e.ma_hv) | set(c.ma_hv) | set(n.ma_hv))

# tin tự viết: bỏ câu app tự điền VÀ câu chép nguyên câu gợi ý slide (bài học từ Chặng 3)
goi = set(x.strip() for x in open("work/3-labeling/cau_goi_y_slide.txt", encoding="utf-8") if x.strip())
c["tu_dien"] = c.cau_hoc_vien_viet.str.contains("giải thích giúp mình đoạn này|Vì sao mình chọn sai câu này", case=False, na=False)
c["chep"] = c.cau_hoc_vien_viet.fillna("").str.strip().str.strip('"').str.strip().isin(goi)
c["tu_viet"] = ~c.tu_dien & ~c.chep

# xem hết (N3)
def tach(x): return [tuple(map(float, p.split("-"))) for p in str(x).split(";") if "-" in p]
def gop(ds):
    out = []
    for a, b in sorted(ds):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
f = e[(e.su_kien == "video_segments_flushed") & e.cac_doan_da_xem.notna()]
doan = f.groupby(["ma_hv", "video"]).cac_doan_da_xem.apply(lambda x: gop([d for s in x for d in tach(s)])).rename("doan").reset_index()
P = e[e.su_kien == "video_opened"][["ma_hv", "video"]].drop_duplicates().merge(doan, how="left").merge(v[["video", "do_dai_giay"]])
P = P[P.do_dai_giay.notna()].copy()
P["ty_le"] = [sum(b - a for a, b in d) / L if isinstance(d, list) else 0 for d, L in zip(P.doan, P.do_dai_giay)]
P["het"] = P.ty_le >= 0.8

# ngày có hành vi học (N5)
hv = pd.concat([e[e.su_kien == "video_opened"][["ma_hv", "thoi_diem_vn"]],
                c[c.tu_viet][["ma_hv", "thoi_diem_vn"]], n[["ma_hv", "thoi_diem_vn"]]])
hv["d"] = hv.thoi_diem_vn.dt.normalize()

U = pd.DataFrame(index=pd.Index(HD, name="ma_hv"))
U["nhom_lop"] = nhom_lop.reindex(U.index)
U["so_ngay"] = hv.groupby("ma_hv").d.nunique()
U["so_tuan"] = hv.assign(w=hv.d - pd.to_timedelta(hv.d.dt.dayofweek, unit="D")).groupby("ma_hv").w.nunique()
U["video_mo"] = P.groupby("ma_hv").size()
U["video_het"] = P.groupby("ma_hv").het.sum()
U["tin_tu_viet"] = c[c.tu_viet].groupby("ma_hv").size()
U["tin_bam_nut"] = c[~c.tu_viet].groupby("ma_hv").size()
U["tra_loi_ban_hoc_ai"] = c[c.tu_viet & (c.kieu == "reply")].groupby("ma_hv").size()
U["y_so"] = nb.groupby("ma_hv").size()
U["nho_nhan_xet"] = nb.groupby("ma_hv").so_lan_nho_nhan_xet.sum()
U["mo_so"] = n[n.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size()
U = U.fillna({k: 0 for k in U.columns if k != "nhom_lop"})
for k in U.columns:
    if k != "nhom_lop": U[k] = U[k].astype(int)

# ---- định nghĩa nhóm (ngưỡng đặt sau khi xem phân bố, xem 4-segments.md) ----
DEU = (U.so_ngay >= 3) & (U.so_tuan >= 2)                                   # quay lại theo nhịp, nhiều tuần
CHU_DONG = (U.tin_tu_viet >= 5) | (U.tra_loi_ban_hoc_ai >= 2) | (U.y_so >= 1)
U["nhom"] = "Ghé qua"
U.loc[DEU, "nhom"] = "Học đều"
U.loc[DEU & CHU_DONG, "nhom"] = "Học chủ động"

if "--phan-bo" in sys.argv:
    for k in ["so_ngay", "so_tuan", "video_het", "tin_tu_viet", "tra_loi_ban_hoc_ai", "y_so"]:
        print(k, U[k].describe(percentiles=[.25, .5, .75, .9, .95]).round(1).to_dict())
    print((U.so_ngay.clip(upper=10)).value_counts().sort_index().to_dict())
    sys.exit()

thu_tu = ["Ghé qua", "Học đều", "Học chủ động"]
G = U.groupby("nhom")
bang = pd.DataFrame({
    "so_nguoi": G.size(),
    "pct": (100 * G.size() / len(U)).round(1),
    "ngay_tb": G.so_ngay.median(),
    "tuan_tb": G.so_tuan.median(),
    "video_mo_tb": G.video_mo.median(),
    "video_het_tb": G.video_het.median(),
    "ty_le_cap_het": (100 * G.video_het.sum() / G.video_mo.sum()).round(1),
    "pct_co_tu_viet": (100 * G.tin_tu_viet.apply(lambda s: (s > 0).mean())).round(1),
    "tin_tu_viet_tb": G.tin_tu_viet.mean().round(1),
    "pct_tra_loi_ai": (100 * G.tra_loi_ban_hoc_ai.apply(lambda s: (s > 0).mean())).round(1),
    "pct_bam_nut": (100 * G.tin_bam_nut.sum() / (G.tin_bam_nut.sum() + G.tin_tu_viet.sum())).round(1),
    "pct_viet_so": (100 * G.y_so.apply(lambda s: (s > 0).mean())).round(1),
    "pct_mo_so": (100 * G.mo_so.apply(lambda s: (s > 0).mean())).round(1),
}).reindex(thu_tu)
print(f"Người hoạt động: {len(U)}")
print(bang.to_string())
print("\nNhóm lớp trong Học chủ động:", U[U.nhom == "Học chủ động"].nhom_lop.value_counts().to_dict())
print("Nhóm lớp toàn bộ:", U.nhom_lop.value_counts().head(8).to_dict())

# độ sâu (nhãn A, mẫu 300 tin của Chặng 3) theo nhóm: KHÔNG dùng để chia nhóm nên so được
lab = pd.read_csv("work/3-labeling/labels.csv").merge(pd.read_csv("data/05_tutor_chat.csv")[["ma_tin", "ma_hv"]])
lab = lab.merge(U[["nhom"]], left_on="ma_hv", right_index=True)
sau = lab.nhan_A.isin(["hoi_sau", "neu_y_rieng"]); thap = lab.nhan_A.isin(["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan"])
print("\nĐộ sâu trong mẫu 300 tin theo nhóm (số tin, % mức 3-4, % mức 0-1):")
do_sau = lab.assign(s=sau, t=thap).groupby("nhom").agg(so_tin=("s", "size"), muc34=("s", "mean"), muc01=("t", "mean"))
do_sau[["muc34", "muc01"]] = (100 * do_sau[["muc34", "muc01"]]).round(1)
print(do_sau.reindex(thu_tu).to_string())

# phân bố 4 mức (biểu đồ dashboard): toàn mẫu 300 và theo nhóm
MUC = {"coc_loc": "0 · Không về bài", "ngoai_bai": "0 · Không về bài", "bam_nut": "1 · Bị động", "dap_ngan": "1 · Bị động",
       "tu_hoi": "2 · Tự hỏi", "hoi_sau": "3–4 · Đào sâu, nêu ý", "neu_y_rieng": "3–4 · Đào sâu, nêu ý"}
all300 = pd.read_csv("work/3-labeling/labels.csv")
muc = {"Toàn mẫu 300 tin": (100 * all300.nhan_A.map(MUC).value_counts(normalize=True)).round(1).to_dict()}
for g in thu_tu:
    s = lab[lab.nhom == g].nhan_A.map(MUC)
    muc[f"{g} ({len(s)} tin)"] = (100 * s.value_counts(normalize=True)).round(1).to_dict()
print("\nPhân bố mức:", json.dumps(muc, ensure_ascii=False))

pro = U[U.nhom == "Học chủ động"].sort_values(["tin_tu_viet", "tra_loi_ban_hoc_ai"], ascending=False)
print("\nTop Học chủ động:")
print(pro.head(15).to_string())

json.dump({"bang": bang.reset_index().to_dict("records"), "do_sau": do_sau.reindex(thu_tu).reset_index().to_dict("records"),
           "tong": len(U), "muc": muc}, open("work/dashboard/phan_nhom.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
U.drop(columns=[]).to_csv("work/scripts/nguoi_dung_nhom.csv")
