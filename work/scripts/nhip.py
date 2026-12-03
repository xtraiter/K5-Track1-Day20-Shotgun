import pandas as pd

e = pd.read_csv("data/04_video_events.csv", parse_dates=["thoi_diem_vn"])
o = e[e.su_kien == "video_opened"].copy()   # mỗi lần mở video
o["ngay"] = o.thoi_diem_vn.dt.date

print("== 1. Số người mở video mỗi ngày (từ 01/11) ==")
d = o.groupby("ngay").ma_hv.nunique()
print(d[d.index >= pd.Timestamp("2026-11-01").date()].to_string())

print("\n== 2. Số lượt mở video theo thứ trong tuần ==")
print(o.thoi_diem_vn.dt.day_name().value_counts().to_string())

print("\n== 3. Số lượt mở video theo giờ trong ngày ==")
print(o.thoi_diem_vn.dt.hour.value_counts().sort_index().to_string())

print("\n== 4. Nội dung ngày học N được xem vào những ngày nào ==")
g = o.groupby("ngay_hoc").agg(
    ngay_dau=("ngay", "min"),
    ngay_giua=("thoi_diem_vn", "median"),
    so_nguoi=("ma_hv", "nunique"))
print(g.to_string())