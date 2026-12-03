import pandas as pd

l = pd.read_csv("data/01_learners.csv")
giu = set(l[~l.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv)   # sau N1

def doc(f):
    d = pd.read_csv("data/" + f, parse_dates=["thoi_diem_vn"])
    return d[d.ma_hv.isin(giu)]

s, e, c = doc("02_app_sessions.csv"), doc("04_video_events.csv"), doc("05_tutor_chat.csv")
m, n = doc("06_ai_classmate_messages.csv"), doc("08_notebook_events.csv")
T = "2026-10-07"

A = set(s.ma_hv) | set(e.ma_hv) | set(c.ma_hv) | set(m.ma_hv) | set(n.ma_hv)
C = set(e[e.thoi_diem_vn >= T].ma_hv) | set(c[c.thoi_diem_vn >= T].ma_hv) | set(n.ma_hv)

mo_video = set(e[e.su_kien == "video_opened"].ma_hv)
for ten, hd, chat in [("A: moi file, toan bo", A, set(c.ma_hv)),
                      ("C: hanh vi hoc, tu 07/10", C, set(c[c.thoi_diem_vn >= T].ma_hv))]:
    print(f"{ten}: {len(hd)} nguoi | % mo video {100*len(mo_video & hd)/len(hd):.1f}"
          f" | % nhan AI {100*len(chat & hd)/len(hd):.1f}")

print("Chi dang nhap, khong hanh vi:", len(A - (set(e.ma_hv) | set(c.ma_hv) | set(n.ma_hv))))
print("Co chat nhung khong co phien (02):", len(set(c.ma_hv) - set(s.ma_hv)))