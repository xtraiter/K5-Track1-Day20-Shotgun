import pandas as pd

l = pd.read_csv("data/01_learners.csv")
e = pd.read_csv("data/04_video_events.csv", parse_dates=["thoi_diem_vn"])
c = pd.read_csv("data/05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
s = pd.read_csv("data/02_app_sessions.csv")
m = pd.read_csv("data/06_ai_classmate_messages.csv")
n = pd.read_csv("data/08_notebook_events.csv")

# ai có ít nhất một dấu vết ở bất kỳ file hành vi nào
co_dau_vet = set(e.ma_hv) | set(c.ma_hv) | set(s.ma_hv) | set(m.ma_hv) | set(n.ma_hv)
l["co_dau_vet"] = l.ma_hv.isin(co_dau_vet)
l["so_tin_ai"] = l.ma_hv.map(c.ma_hv.value_counts()).fillna(0)
l["so_dau_vet_video"] = l.ma_hv.map(e.ma_hv.value_counts()).fillna(0)
dau = pd.concat([e[["ma_hv", "thoi_diem_vn"]], c[["ma_hv", "thoi_diem_vn"]]])
l["dau_vet_dau_tien"] = l.ma_hv.map(dau.groupby("ma_hv").thoi_diem_vn.min())

print("== 1. Theo nhóm lớp ==")
g = l.groupby(["nhom_lop", "khoa"], dropna=False).agg(
    so_tk=("ma_hv", "size"),
    co_dau_vet=("co_dau_vet", "sum"),
    tong_tin_ai=("so_tin_ai", "sum"),
    tin_nhieu_nhat_1_nguoi=("so_tin_ai", "max"),
    bat_dau_som_nhat=("dau_vet_dau_tien", "min"))
print(g.to_string())
print("\nTổng tài khoản:", len(l), "| có dấu vết:", l.co_dau_vet.sum(),
      "| chưa từng dùng:", (~l.co_dau_vet).sum())

print("\n== 2. 10 tài khoản nhắn AI nhiều nhất ==")
print(l.sort_values("so_tin_ai", ascending=False)
       .head(10)[["ma_hv", "nhom_lop", "so_tin_ai", "so_dau_vet_video"]].to_string())
print("\n== 3. Các số chính theo 3 cách lọc ==")
for ten, bo in [("Khong loc", []),
                ("Bo dev + labcoach", ["dev", "labcoach-k3"]),
                ("Bo them (khong ghi)", ["dev", "labcoach-k3", "(không ghi)"])]:
    giu = set(l[~l.nhom_lop.isin(bo)].ma_hv)
    hd = co_dau_vet & giu
    cc = c[c.ma_hv.isin(giu)]
    print(f"{ten}: tk={len(giu)} | co dau vet={len(hd)} | tin AI={len(cc)} | "
          f"nguoi nhan AI={cc.ma_hv.nunique()} | "
          f"%hd nhan AI={100*cc.ma_hv.nunique()/len(hd):.1f}")