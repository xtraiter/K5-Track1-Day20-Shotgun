import pandas as pd

l = pd.read_csv("data/01_learners.csv")
giu = set(l[~l.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv)          # N1
v = pd.read_csv("data/03_videos.csv")
e = pd.read_csv("data/04_video_events.csv", parse_dates=["thoi_diem_vn"])
e = e[e.ma_hv.isin(giu) & (e.thoi_diem_vn >= "2026-10-07")]            # N2

def tach(s):            # "0-13.7;20-30" -> [(0,13.7),(20,30)]
    out = []
    for p in str(s).split(";"):
        if "-" in p:
            a, b = p.split("-")
            out.append((float(a), float(b)))
    return out

def gop(ds):            # gộp đoạn trùng, mỗi giây chỉ tính một lần
    tong, dau, cuoi = 0, None, None
    for a, b in sorted(ds):
        if dau is None:
            dau, cuoi = a, b
        elif a <= cuoi:
            cuoi = max(cuoi, b)
        else:
            tong += cuoi - dau
            dau, cuoi = a, b
    return tong + (cuoi - dau if dau is not None else 0)

f = e[(e.su_kien == "video_segments_flushed") & e.cac_doan_da_xem.notna()]
doan = f.groupby(["ma_hv", "video"]).cac_doan_da_xem.apply(
    lambda x: [d for s in x for d in tach(s)]).reset_index()
doan["gop"] = doan.cac_doan_da_xem.apply(gop)
doan["cong_thang"] = doan.cac_doan_da_xem.apply(lambda ds: sum(b - a for a, b in ds))

cap = e[e.su_kien == "video_opened"][["ma_hv", "video"]].drop_duplicates()
P = cap.merge(doan[["ma_hv", "video", "gop", "cong_thang"]], how="left").fillna(0)
P = P.merge(v[["video", "do_dai_giay"]], how="left")
print("Cap nguoi x video:", len(P), "| bo vi video khong co do dai:", P.do_dai_giay.isna().sum())
P = P[P.do_dai_giay.notna()].copy()
P["ty_le"] = P.gop / P.do_dai_giay
ended = set(map(tuple, e[e.su_kien == "video_ended"][["ma_hv", "video"]].values))
P["ended"] = [(a, b) in ended for a, b in zip(P.ma_hv, P.video)]

for t in [0.5, 0.8, 0.9]:
    print(f"Gop doan >= {t:.0%}: {100*(P.ty_le >= t).mean():.1f}%")
print(f"Cong thang >= 80%: {100*(P.cong_thang/P.do_dai_giay >= .8).mean():.1f}%"
      f" | cap vuot 100%: {(P.cong_thang > P.do_dai_giay).sum()}")
print(f"Co video_ended: {100*P.ended.mean():.1f}%")
print("Ended nhung phat < 80%:", (P.ended & (P.ty_le < .8)).sum(),
      "| phat >= 80% nhung khong ended:", (~P.ended & (P.ty_le >= .8)).sum())
nguoi = P.groupby("ma_hv").ty_le.apply(lambda x: (x >= .8).any())
print(f"% nguoi xem het >= 1 video: {100*nguoi.mean():.1f}% ({nguoi.sum()}/{len(nguoi)})")
P.to_csv("work/scripts/cap_nguoi_video.csv", index=False)   # dùng cho kiểm tay ở Bước 4