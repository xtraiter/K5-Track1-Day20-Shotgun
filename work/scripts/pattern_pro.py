# Chặng 4 · Kiểm hai pattern đọc được ở 4 pro user trên TOÀN BỘ người hoạt động (không chỉ 4 người)
#   py work/scripts/pattern_pro.py   (cần chạy phan_nhom.py trước để có nguoi_dung_nhom.csv)
# 1) AI trả lời "Phần này ngoài bài giảng" cho lượt BÔI ĐEN một đoạn của bài (đoạn đó chắc chắn thuộc bài)
# 2) Sau khi AI sửa ("Gần đúng, nhưng…") hoặc hỏi ngược (câu trả lời kết bằng "?"),
#    người học có viết tiếp (tin tự viết, cùng video, trong 15 phút) không
# 3) Phân bố mức của 4 pro user (nhãn A trong work/4-pro-labels.csv, model gắn theo prompt v2)
import pandas as pd
U = pd.read_csv("work/scripts/nguoi_dung_nhom.csv")[["ma_hv", "nhom"]]
c = pd.read_csv("data/05_tutor_chat.csv", parse_dates=["thoi_diem_vn"]).merge(U).sort_values(["ma_hv", "thoi_diem_vn"])
goi = set(x.strip() for x in open("work/3-labeling/cau_goi_y_slide.txt", encoding="utf-8") if x.strip())
hv = c.cau_hoc_vien_viet.fillna(""); ai = c.cau_ai_tra_loi.fillna("").str.strip()
c["boi_den"] = hv.str.contains("giải thích giúp mình đoạn này", case=False)
c["nut"] = hv.str.contains("giải thích giúp mình đoạn này|Vì sao mình chọn sai câu này", case=False) | hv.str.strip().str.strip('"').str.strip().isin(goi)
c["ngoai_bai"] = ai.str.lower().str.startswith("phần này ngoài bài giảng")

print("1) Lượt bôi đen bị AI mở đầu 'Phần này ngoài bài giảng'")
b = c[c.boi_den]
for ten, s in [("trước 18/11", b[b.thoi_diem_vn < "2026-11-18"]), ("từ 18/11", b[b.thoi_diem_vn >= "2026-11-18"]), ("cả kỳ", b)]:
    print(f"   {ten}: {s.ngoai_bai.sum()}/{len(s)} = {100*s.ngoai_bai.mean():.1f}%")
print(f"   người từng gặp: {b[b.ngoai_bai].ma_hv.nunique()}/{b.ma_hv.nunique()} người từng bôi đen")
print(b.groupby("nhom").ngoai_bai.agg(so_luot="size", bi_noi_ngoai_bai="sum").to_string())

g = c.groupby("ma_hv")
c["t_sau"], c["vid_sau"], c["nut_sau"] = g.thoi_diem_vn.shift(-1), g.video.shift(-1), g.nut.shift(-1)
c["viet_tiep"] = ((c.t_sau - c.thoi_diem_vn) <= pd.Timedelta(minutes=15)) & (c.vid_sau == c.video) & (c.nut_sau == False)
print("\n2) Người học viết tiếp sau khi AI sửa / hỏi ngược (tin tự viết, cùng video, <= 15 phút)")
for ten, m in [("AI sửa 'Gần đúng, nhưng'", ai.str.lower().str.startswith("gần đúng")), ("AI hỏi ngược (kết bằng ?)", ai.str.endswith("?"))]:
    s = c[m]
    print(f"   {ten}: {s.viet_tiep.sum()}/{len(s)} = {100*s.viet_tiep.mean():.1f}%")
    print(s.groupby("nhom").viet_tiep.agg(so_luot="size", viet_tiep="sum").to_string())

print("\n3) 4 pro user: % tin theo mức (0 không về bài, 1 bị động, 2 tự hỏi, 3 đào sâu/nêu ý)")
M = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 3}
P = pd.read_csv("work/4-pro-labels.csv"); P["muc"] = P.nhan_A.map(M)
print("   gộp", len(P), "tin:", (100 * P.muc.value_counts(normalize=True)).round(1).sort_index().to_dict())
for h, d in P.groupby("ma_hv", sort=False):
    print("  ", h, len(d), "tin:", d.nhan_A.value_counts().to_dict(), "| mức 3:", f"{100*(d.muc==3).mean():.0f}%")
