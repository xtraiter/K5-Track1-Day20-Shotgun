# Chặng 3 · Lấy mẫu tin để gắn nhãn
#   - 50 tin để dựng bộ nhãn B (random_state=3)
#   - 300 tin cho model gắn nhãn (random_state=20), không trùng 30 tin của phiếu gắn tay
# Đã lọc tài khoản dev, labcoach-k3 (như Chặng 2, N1).
# Ngữ cảnh mỗi tin (giống phiếu gắn tay): lời AI đang được trả lời, và tin trước của cùng người,
# cùng video, cách không quá 45 phút.
# File đầu ra CÓ CHỮ người học, nên ghi ra thư mục ngoài repo (tham số dòng lệnh), không commit.
#   py work/scripts/mau_chang3.py <thu_muc_ra>
import sys, os, pandas as pd

out = sys.argv[1]
os.makedirs(out, exist_ok=True)

l = pd.read_csv("data/01_learners.csv")
giu = set(l[~l.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv)
c = pd.read_csv("data/05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
c = c[c.ma_hv.isin(giu)].sort_values(["ma_hv", "video", "thoi_diem_vn"]).copy()

# tin trước của cùng người, cùng video, cách <= 45 phút
g = c.groupby(["ma_hv", "video"])
c["tin_truoc"] = g.cau_hoc_vien_viet.shift(1)
c["t_truoc"] = g.thoi_diem_vn.shift(1)
c.loc[(c.thoi_diem_vn - c.t_truoc) > pd.Timedelta(minutes=45), "tin_truoc"] = None
c["ai_tra_loi_truoc"] = g.cau_ai_tra_loi.shift(1)
c.loc[c.tin_truoc.isna(), "ai_tra_loi_truoc"] = None

cot = ["ma_tin", "kenh", "kieu", "agent_duoc_goi", "dang_lam_bai",
       "loi_ai_dang_duoc_tra_loi", "tin_truoc", "ai_tra_loi_truoc", "cau_hoc_vien_viet"]

phieu = pd.read_csv("data/hand_label_sheet.csv").ma_tin
c[c.ma_tin.isin(phieu)][cot].to_csv(f"{out}/phieu30.csv", index=False)

con = c[~c.ma_tin.isin(phieu)]
mau300 = con.sample(300, random_state=20).sort_values("ma_tin")
mau300[cot].to_csv(f"{out}/mau300.csv", index=False)
mau300[["ma_tin"]].to_csv("work/3-labeling/mau300_ma_tin.csv", index=False)   # chỉ mã tin, được commit

mau50 = c.sample(50, random_state=3).sort_values("ma_tin")
mau50[cot].to_csv(f"{out}/mau50.csv", index=False)

print("sau loc:", len(c), "| phieu:", c.ma_tin.isin(phieu).sum(), "| mau300:", len(mau300), "| mau50:", len(mau50))
print("mau300 kieu:", mau300.kieu.value_counts().to_dict())
