# Tính các bảng tổng hợp cho dashboard (chỉ số đã tổng hợp, không có chữ người học)
import json, pandas as pd, numpy as np

l = pd.read_csv("data/01_learners.csv")
giu = set(l[~l.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv)            # N1
nhom = l.set_index("ma_hv").nhom_lop
T0, RA_MAT, END = pd.Timestamp("2026-10-07"), pd.Timestamp("2026-11-17"), pd.Timestamp("2026-11-30")

def doc(f):                                                              # N2
    d = pd.read_csv("data/" + f, parse_dates=["thoi_diem_vn"])
    return d[d.ma_hv.isin(giu) & (d.thoi_diem_vn >= T0)]
s, e, c, n = doc("02_app_sessions.csv"), doc("04_video_events.csv"), doc("05_tutor_chat.csv"), doc("08_notebook_events.csv")
v = pd.read_csv("data/03_videos.csv")
nb = pd.read_csv("data/07_notebook_entries.csv"); nb = nb[nb.ma_hv.isin(giu)]
HD = set(e.ma_hv) | set(c.ma_hv) | set(n.ma_hv)
c["tu_dien"] = c.cau_hoc_vien_viet.str.contains("giải thích giúp mình đoạn này|Vì sao mình chọn sai câu này", case=False, na=False)
pct = lambda a, b: round(100 * a / b, 1) if b else None

# ---- video: cặp người × video (N3) ----
def tach(x): return [tuple(map(float, p.split("-"))) for p in str(x).split(";") if "-" in p]
def gop_list(ds):
    out = []
    for a, b in sorted(ds):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
f = e[(e.su_kien == "video_segments_flushed") & e.cac_doan_da_xem.notna()].sort_values("thoi_diem_vn")
doan = f.groupby(["ma_hv", "video"]).cac_doan_da_xem.apply(lambda x: gop_list([d for s_ in x for d in tach(s_)])).rename("doan").reset_index()
dau = e[e.su_kien == "video_opened"].groupby(["ma_hv", "video"]).agg(t_mo=("thoi_diem_vn", "min"), ngay_hoc=("ngay_hoc", "first")).reset_index()
P = dau.merge(doan, how="left").merge(v[["video", "do_dai_giay"]], how="left")
P = P[P.do_dai_giay.notna()].copy()
P["doan"] = P.doan.apply(lambda d: d if isinstance(d, list) else [])
P["ty_le"] = P.apply(lambda r: sum(b - a for a, b in r.doan) / r.do_dai_giay, axis=1)
P["het"] = P.ty_le >= 0.8
# thời điểm xem hết (để tính activation)
t_het = {}
for (h, vid), g in f.merge(v[["video", "do_dai_giay"]]).groupby(["ma_hv", "video"]):
    L = g.do_dai_giay.iloc[0]; ds = []
    if pd.isna(L): continue
    for t, x, nh in zip(g.thoi_diem_vn, g.cac_doan_da_xem, g.ngay_hoc):
        ds += tach(x)
        if sum(b - a for a, b in gop_list(ds)) >= 0.8 * L: t_het[(h, vid)] = (nh, t); break
done = pd.DataFrame([(h, nh, t) for (h, _), (nh, t) in t_het.items()], columns=["ma_hv", "ngay_hoc", "t"])

# đường "còn xem tới mốc %"
moc = list(range(0, 101, 2))
def phu(doan, L, p):
    x = min(p / 100 * L, L - 0.5)
    return any(a <= x <= b for a, b in doan)
con_xem = [pct(sum(phu(d, L, p) for d, L in zip(P.doan, P.do_dai_giay)), len(P)) for p in moc]

# ---- hành động tự tạo ý, activation (Chặng 2, Bước 1) ----
tu_viet = c[~c.tu_dien][["ma_hv", "ngay_hoc", "thoi_diem_vn"]].rename(columns={"thoi_diem_vn": "t"})
vl = nb[nb.so_lan_nho_nhan_xet >= 2][["ma_hv", "ngay_hoc", "cap_nhat_luc_vn"]].rename(columns={"cap_nhat_luc_vn": "t"})
vl["t"] = pd.to_datetime(vl.t)
tu_tao = pd.concat([tu_viet, vl])
a = (done.groupby(["ma_hv", "ngay_hoc"]).t.min().rename("tv").reset_index()
     .merge(tu_tao.groupby(["ma_hv", "ngay_hoc"]).t.min().rename("ts").reset_index()))
a["t"] = a[["tv", "ts"]].max(axis=1)
act = pd.concat([e[e.su_kien == "video_opened"][["ma_hv", "thoi_diem_vn"]],
                 c[~c.tu_dien][["ma_hv", "thoi_diem_vn"]], n[["ma_hv", "thoi_diem_vn"]]])
first = act.groupby("ma_hv").thoi_diem_vn.min()
t_act = a.groupby("ma_hv").t.min()
activated = t_act[(t_act - first.reindex(t_act.index)) <= pd.Timedelta(days=7)]
K4 = {h for h in HD if nhom.get(h) in ("3A", "3B")}
AI20K = {h for h in HD if str(nhom.get(h)).startswith("AI20K")}

# ---- retention tuần (N5) ----
tuan = lambda t: t.dt.normalize() - pd.to_timedelta(t.dt.dayofweek, unit="D")
act["wk"] = tuan(act.thoi_diem_vn)
w0 = tuan(activated.to_frame("t").t).rename("w0")
R = act.merge(w0, left_on="ma_hv", right_index=True); R["k"] = (R.wk - R.w0).dt.days // 7
ret = {}
for k in [1, 2, 3]:
    du = w0[w0 + pd.Timedelta(days=7 * k + 6) <= END]
    ret[k] = (R[(R.k == k) & R.ma_hv.isin(du.index)].ma_hv.nunique(), len(du))

# ---- so trước / sau 17/11 ----
trc, sau = P[P.t_mo < RA_MAT], P[P.t_mo >= RA_MAT]
hd_trc = set(e[e.thoi_diem_vn < RA_MAT].ma_hv) | set(c[c.thoi_diem_vn < RA_MAT].ma_hv)
hd_sau = set(e[e.thoi_diem_vn >= RA_MAT].ma_hv) | set(c[c.thoi_diem_vn >= RA_MAT].ma_hv) | set(n.ma_hv)
tv_trc = set(c[(~c.tu_dien) & (c.thoi_diem_vn < RA_MAT)].ma_hv); tv_sau = set(c[(~c.tu_dien) & (c.thoi_diem_vn >= RA_MAT)].ma_hv)
hl = c[c.lan_hoi_thu_ve_cung_cau.notna()]
hl_trc, hl_sau = hl[hl.thoi_diem_vn < RA_MAT], hl[hl.thoi_diem_vn >= RA_MAT]

the = {
  "activation": {"so": pct(len(activated), len(HD)), "tu": len(activated), "mau": len(HD),
                 "k4": pct(len(set(activated.index) & K4), len(K4)), "ai20k": pct(len(set(activated.index) & AI20K), len(AI20K))},
  "xem_het": {"so": pct(P.het.sum(), len(P)), "tu": int(P.het.sum()), "mau": len(P),
              "truoc": pct(trc.het.sum(), len(trc)), "sau": pct(sau.het.sum(), len(sau))},
  "retention": {f"tuan{k}": {"so": pct(*ret[k]), "tu": ret[k][0], "mau": ret[k][1]} for k in ret},
  "tu_viet_ai": {"so": pct(len(set(tu_viet.ma_hv) & HD), len(HD)), "tu": len(set(tu_viet.ma_hv) & HD), "mau": len(HD),
                 "truoc": pct(len(tv_trc & hd_trc), len(hd_trc)), "sau": pct(len(tv_sau & hd_sau), len(hd_sau)),
                 "ty_le_tin_bam_nut": pct(c.tu_dien.sum(), len(c)), "tong_tin": len(c)},
  "so_hieu_bai": {"so": pct(len(set(nb.ma_hv) & hd_sau), len(hd_sau)), "tu": len(set(nb.ma_hv) & hd_sau), "mau": len(hd_sau),
                  "mo_so": pct(len(set(n[n.su_kien == "so_hieu_bai_opened"].ma_hv) & hd_sau), len(hd_sau)),
                  "y_viet_lai": pct((nb.so_lan_nho_nhan_xet >= 2).sum(), len(nb)), "so_y": len(nb)},
  "hoi_lai": {"so": pct((hl.lan_hoi_thu_ve_cung_cau >= 1).sum(), len(hl)), "tu": int((hl.lan_hoi_thu_ve_cung_cau >= 1).sum()), "mau": len(hl),
              "truoc": pct((hl_trc.lan_hoi_thu_ve_cung_cau >= 1).sum(), len(hl_trc)), "sau": pct((hl_sau.lan_hoi_thu_ve_cung_cau >= 1).sum(), len(hl_sau))},
}

# ---- B: trợ giảng AI được hỏi ở đâu (mỗi chấm một tin, chỉ vị trí và ngày học) ----
cc = c[c.vi_tri_trong_video_giay.notna() & c.ngay_hoc.notna()]
cham = {"tu_viet": cc[~cc.tu_dien][["vi_tri_trong_video_giay", "ngay_hoc"]].round(0).values.tolist(),
        "bam_nut": cc[cc.tu_dien][["vi_tri_trong_video_giay", "ngay_hoc"]].round(0).values.tolist()}
phut = (cc.vi_tri_trong_video_giay // 60).clip(upper=14).value_counts().sort_index()

# ---- B: Sổ hiểu bài theo ngày ----
ngay = pd.date_range(RA_MAT, END)
n["d"] = n.thoi_diem_vn.dt.normalize()
so_ngay = {"ngay": [d.strftime("%d/%m") for d in ngay],
           "mo": [n[(n.d == d) & (n.su_kien == "so_hieu_bai_opened")].ma_hv.nunique() for d in ngay],
           "viet": [n[(n.d == d) & (n.su_kien == "so_hieu_bai_reviewed")].ma_hv.nunique() for d in ngay],
           "viet_lai": [n[(n.d == d) & (n.su_kien == "so_hieu_bai_reviewed") & (n.lan_nho_nhan_xet >= 2)].ma_hv.nunique() for d in ngay]}

# ---- kiểm ba giả thuyết ----
reply = set(c[c.kieu == "reply"].ma_hv)
Pn = P.groupby("ma_hv").het.mean()
nguoi_v = set(Pn.index)
h1 = {"co_tra_loi": pct(P[P.ma_hv.isin(reply)].het.sum(), len(P[P.ma_hv.isin(reply)])), "n1": len(nguoi_v & reply),
      "khong": pct(P[~P.ma_hv.isin(reply)].het.sum(), len(P[~P.ma_hv.isin(reply)])), "n0": len(nguoi_v - reply)}
vt = e[e.su_kien == "video_opened"].copy(); vt["wk"] = tuan(vt.thoi_diem_vn)
so_tuan_video = vt.groupby("ma_hv").wk.nunique()
g_tv = set(tu_viet.ma_hv) & HD; g_khac = HD - g_tv
h2 = {"tu_go": pct((so_tuan_video.reindex(list(g_tv)).fillna(0) >= 2).sum(), len(g_tv)), "n1": len(g_tv),
      "khong": pct((so_tuan_video.reindex(list(g_khac)).fillna(0) >= 2).sum(), len(g_khac)), "n0": len(g_khac)}
vs = vt[vt.thoi_diem_vn >= RA_MAT].groupby("ma_hv").thoi_diem_vn.apply(lambda t: t.dt.normalize().nunique())
g_sv = set(nb.ma_hv) & hd_sau; g_sk = hd_sau - g_sv
h3 = {"viet_so": pct((vs.reindex(list(g_sv)).fillna(0) >= 2).sum(), len(g_sv)), "n1": len(g_sv),
      "khong": pct((vs.reindex(list(g_sk)).fillna(0) >= 2).sum(), len(g_sk)), "n0": len(g_sk)}

out = {"the": the, "video_con_xem": {"moc": moc, "pct": con_xem},
       "ai_cham": cham, "ai_theo_phut": {"phut": [int(x) for x in phut.index], "so_tin": phut.tolist()},
       "so_theo_ngay": so_ngay, "gia_thuyet": {"h1": h1, "h2": h2, "h3": h3},
       "nguoi_xem_het_1_video": pct((Pn > 0).sum(), len(Pn))}
json.dump(out, open("work/dashboard/tong_hop.json", "w"), ensure_ascii=False, indent=1, default=int)
print(json.dumps({k: out[k] for k in ["the", "gia_thuyet"]}, ensure_ascii=False, indent=1, default=int))
print("con xem:", dict(zip(moc[::5], con_xem[::5])))
print("ai theo phut:", dict(zip(out["ai_theo_phut"]["phut"], out["ai_theo_phut"]["so_tin"])))
print("so:", so_ngay)
