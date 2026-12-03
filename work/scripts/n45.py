import pandas as pd

l = pd.read_csv("data/01_learners.csv")
giu = set(l[~l.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv)            # N1

def doc(f):                                                              # N2
    d = pd.read_csv("data/" + f, parse_dates=["thoi_diem_vn"])
    return d[d.ma_hv.isin(giu) & (d.thoi_diem_vn >= "2026-10-07")]

s, e = doc("02_app_sessions.csv"), doc("04_video_events.csv")
c, n = doc("05_tutor_chat.csv"), doc("08_notebook_events.csv")
nb = pd.read_csv("data/07_notebook_entries.csv")
nb = nb[nb.ma_hv.isin(giu)]
HD = set(e.ma_hv) | set(c.ma_hv) | set(n.ma_hv)

# ---------- N4: ai dùng Sổ hiểu bài, mẫu số ----------
RA_MAT = pd.Timestamp("2026-11-17")
hd17 = (set(e[e.thoi_diem_vn >= RA_MAT].ma_hv) | set(c[c.thoi_diem_vn >= RA_MAT].ma_hv)
        | set(n.ma_hv))
mo = set(n[n.su_kien == "so_hieu_bai_opened"].ma_hv)
viet = set(nb.ma_hv)
print("== N4 ==")
print("Hoat dong tu 17/11:", len(hd17), "| mo so:", len(mo), "| viet >= 1 y:", len(viet))
for ten, tu in [("Mo tab so", mo), ("Viet >= 1 y", viet)]:
    print(f"{ten}: / tong tk {100*len(tu)/len(giu):.1f}% | / hd toan ky "
          f"{100*len(tu & HD)/len(HD):.1f}% | / hd tu 17/11 {100*len(tu & hd17)/len(hd17):.1f}%")
print(f"Y duoc viet lai (nho nhan xet >= 2): {100*(nb.so_lan_nho_nhan_xet >= 2).mean():.1f}% cua {len(nb)} y")

# ---------- N5: thế nào là quay lại ----------
tu_dien = c.cau_hoc_vien_viet.str.contains(
    "giải thích giúp mình đoạn này|Vì sao mình chọn sai câu này", case=False, na=False)
act = pd.concat([e[e.su_kien == "video_opened"][["ma_hv", "thoi_diem_vn"]],
                 c[~tu_dien][["ma_hv", "thoi_diem_vn"]],
                 n[["ma_hv", "thoi_diem_vn"]]])
ngay = act.groupby("ma_hv").thoi_diem_vn.apply(lambda t: t.dt.normalize().nunique())
phien = s[s.su_kien == "session_started"].groupby("ma_hv").size().reindex(list(HD)).fillna(0)
ngay = ngay.reindex(list(HD)).fillna(0)
print("\n== N5 ==")
print(f"TB ngay hoat dong/nguoi: {ngay.mean():.2f} | TB phien/nguoi: {phien.mean():.2f}")
print("Nguoi co so ngay > so phien:", (ngay > phien).sum(), "| hoat dong ma 0 phien:", ((ngay > 0) & (phien == 0)).sum())
print(f"% quay lai (>= 2 ngay hoat dong): {100*(ngay >= 2).mean():.1f}% | (>= 2 phien): {100*(phien >= 2).mean():.1f}%")