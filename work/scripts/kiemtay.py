import sys
import pandas as pd

P = pd.read_csv("work/scripts/cap_nguoi_video.csv")
mau = P.sample(10, random_state=20)          # hạt giống 20, ai chạy lại cũng ra đúng 10 cặp này

if len(sys.argv) > 1 and sys.argv[1] == "dapan":
    # Bước 2: xem kết quả luật, CHỈ chạy sau khi đã tự kết luận
    mau = mau.assign(luat=(mau.ty_le >= 0.8).map({True: "XEM HET", False: "khong"}))
    print(mau[["ma_hv", "video", "ty_le", "ended", "luat"]].round(2).to_string(index=False))
    sys.exit()

# Bước 1: in dấu vết từng cặp, KHÔNG in kết quả luật
e = pd.read_csv("data/04_video_events.csv")
e = e[e.thoi_diem_vn >= "2026-10-07"]
cot = ["thoi_diem_vn", "su_kien", "mo_tu_giay", "cac_doan_da_xem",
       "ly_do_ghi", "toc_do_phat", "tua_tu_giay", "tua_den_giay"]
for i, (_, r) in enumerate(mau.iterrows(), 1):
    print(f"\n===== Cap {i}: {r.ma_hv} x {r.video} | do dai video: {r.do_dai_giay} giay =====")
    k = e[(e.ma_hv == r.ma_hv) & (e.video == r.video)]
    print(k[cot].to_string(index=False))