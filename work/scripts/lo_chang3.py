# Chặng 3 · Chia mẫu thành các lô để model gắn nhãn
# Đầu vào là file do mau_chang3.py sinh ra (có chữ người học, nằm ngoài repo).
#   py work/scripts/lo_chang3.py <thu_muc_mau> <co_lo>
# Sinh ra: lo_phieu.txt (30 tin phiếu tay), lo_1.txt ... lo_k.txt (mẫu 300 tin)
import sys, html, pandas as pd

d, n = sys.argv[1], int(sys.argv[2])

def s(x, cat=None):
    if not isinstance(x, str): return ""
    x = x if cat is None or len(x) <= cat else x[:cat] + "…"
    return html.escape(x, quote=False)

def khoi(r):
    tt = lambda k: s(getattr(r, k)) or "(trống)"
    return (f'<tin ma_tin="{r.ma_tin}" kieu="{r.kieu}" kenh="{r.kenh}" '
            f'agent_duoc_goi="{s(r.agent_duoc_goi)}" dang_lam_bai="{s(r.dang_lam_bai)}">\n'
            f"<loi_ai_dang_duoc_tra_loi>{tt('loi_ai_dang_duoc_tra_loi')}</loi_ai_dang_duoc_tra_loi>\n"
            f"<tin_truoc_cua_nguoi_hoc>{tt('tin_truoc')}</tin_truoc_cua_nguoi_hoc>\n"
            f"<ai_tra_loi_tin_truoc>{s(r.ai_tra_loi_truoc, 300) or '(trống)'}</ai_tra_loi_tin_truoc>\n"
            f"<cau_hoc_vien_viet>{tt('cau_hoc_vien_viet')}</cau_hoc_vien_viet>\n</tin>\n")

def ghi(df, ten):
    with open(f"{d}/{ten}", "w", encoding="utf-8") as f:
        f.write("".join(khoi(r) for r in df.itertuples()))

ghi(pd.read_csv(f"{d}/phieu30.csv"), "lo_phieu.txt")
m = pd.read_csv(f"{d}/mau300.csv")
for i in range(0, len(m), n):
    ghi(m.iloc[i:i + n], f"lo_{i // n + 1}.txt")
print("so lo:", -(-len(m) // n))
