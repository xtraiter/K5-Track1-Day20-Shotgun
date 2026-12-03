# Chặng 4 · Dựng hồ sơ hành vi cho các pro user để đọc kỹ
#   py work/scripts/ho_so_pro.py <thu_muc_ra> HV... HV...
# Mỗi người: ho_so_<ma>.md (hội thoại AI, tóm tắt video, sổ) và lo_<ma>.txt (tin để gắn nhãn A theo prompt v2).
# Có chữ người học -> ghi ra ngoài repo, không commit.
import sys, os, html, pandas as pd

out, ds = sys.argv[1], sys.argv[2:]
os.makedirs(out, exist_ok=True)
c = pd.read_csv("data/05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
e = pd.read_csv("data/04_video_events.csv", parse_dates=["thoi_diem_vn"])
v = pd.read_csv("data/03_videos.csv")
nb = pd.read_csv("data/07_notebook_entries.csv")
n = pd.read_csv("data/08_notebook_events.csv", parse_dates=["thoi_diem_vn"])
s = pd.read_csv("data/02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
l = pd.read_csv("data/01_learners.csv").set_index("ma_hv")

def tach(x): return [tuple(map(float, p.split("-"))) for p in str(x).split(";") if "-" in p]
def gop(dd):
    o = []
    for a, b in sorted(dd):
        if o and a <= o[-1][1]: o[-1][1] = max(o[-1][1], b)
        else: o.append([a, b])
    return o
esc = lambda x, k=None: "" if not isinstance(x, str) else html.escape(x if k is None or len(x) <= k else x[:k] + "…", quote=False)

for h in ds:
    x = c[c.ma_hv == h].sort_values("thoi_diem_vn").copy()
    # ngữ cảnh như Chặng 3: tin trước cùng video <= 45 phút
    g = x.groupby("video")
    x["tin_truoc"] = g.cau_hoc_vien_viet.shift(1); x["t_truoc"] = g.thoi_diem_vn.shift(1)
    x["ai_truoc"] = g.cau_ai_tra_loi.shift(1)
    xa = (x.thoi_diem_vn - x.t_truoc) > pd.Timedelta(minutes=45)
    x.loc[xa, ["tin_truoc", "ai_truoc"]] = None
    with open(f"{out}/lo_{h}.txt", "w", encoding="utf-8") as f:
        for r in x.itertuples():
            f.write(f'<tin ma_tin="{r.ma_tin}" kieu="{r.kieu}" kenh="{r.kenh}" agent_duoc_goi="{esc(r.agent_duoc_goi)}" dang_lam_bai="{esc(r.dang_lam_bai)}">\n'
                    f"<loi_ai_dang_duoc_tra_loi>{esc(r.loi_ai_dang_duoc_tra_loi) or '(trống)'}</loi_ai_dang_duoc_tra_loi>\n"
                    f"<tin_truoc_cua_nguoi_hoc>{esc(r.tin_truoc) or '(trống)'}</tin_truoc_cua_nguoi_hoc>\n"
                    f"<ai_tra_loi_tin_truoc>{esc(r.ai_truoc, 300) or '(trống)'}</ai_tra_loi_tin_truoc>\n"
                    f"<cau_hoc_vien_viet>{esc(r.cau_hoc_vien_viet) or '(trống)'}</cau_hoc_vien_viet>\n</tin>\n")

    L = []
    L.append(f"# Hồ sơ {h} · nhóm lớp {l.nhom_lop.get(h)} · khoá {l.khoa.get(h)}\n")
    ss = s[s.ma_hv == h]
    L.append(f"## Phiên dùng app (file 02)\n- {len(ss[ss.su_kien=='session_started'])} phiên; thiết bị: {ss.thiet_bi.value_counts().to_dict()}; màn mở: {ss.man_hinh.value_counts().to_dict()}\n")
    # video
    ev = e[e.ma_hv == h]
    rows = []
    for vid, gv in ev.groupby("video"):
        Ld = v.set_index("video").do_dai_giay.get(vid)
        dd = gop([d for t in gv[gv.su_kien == "video_segments_flushed"].cac_doan_da_xem.dropna() for d in tach(t)])
        phat = sum(b - a for a, b in dd)
        fl = gv[gv.su_kien == "video_segments_flushed"]
        rows.append((gv.thoi_diem_vn.min(), vid, gv.ngay_hoc.iloc[0], Ld, round(100 * phat / Ld) if Ld and Ld == Ld else None,
                     (gv.su_kien == "video_opened").sum(), int(fl.so_lan_dung.fillna(0).sum()), int(fl.so_lan_chuyen_tab.fillna(0).sum()),
                     sorted(set(fl.toc_do_phat.dropna())), (gv.su_kien == "video_seeked").sum(), int(gv.tua_qua_cau_hoi.fillna(0).sum()),
                     (gv.su_kien == "video_ended").sum(), round((gv.thoi_diem_vn.max() - gv.thoi_diem_vn.min()).total_seconds() / 60)))
    L.append("## Video (file 04): mỗi dòng một video\n| lần mở đầu | video | ngày học | độ dài (s) | % đã phát (gộp trùng) | số lần mở | dừng | chuyển tab | tốc độ | số lần tua | tua qua câu hỏi | ended | phút từ mở đầu tới dấu vết cuối |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: r[0]):
        L.append("| " + " | ".join(str(z) for z in (r[0].strftime("%d/%m %H:%M"),) + r[1:]) + " |")
    hv = pd.concat([ev.thoi_diem_vn, x.thoi_diem_vn, n[n.ma_hv == h].thoi_diem_vn])
    L.append(f"\nNgày có hoạt động: {sorted(hv.dt.strftime('%d/%m (%a)').unique(), key=lambda z: z[3:5]+z[:2])}")
    L.append(f"Giờ hoạt động (số dấu vết theo giờ): {hv.dt.hour.value_counts().sort_index().to_dict()}\n")
    # chat
    L.append(f"## Hội thoại với AI (file 05): {len(x)} tin, theo thời gian\n")
    for r in x.itertuples():
        L.append(f"### {r.ma_tin} · {r.thoi_diem_vn:%d/%m %H:%M} · ngày học {r.ngay_hoc} · {r.video} @ {r.vi_tri_trong_video_giay}s · {r.kenh}/{r.kieu} · gửi {r.agent_duoc_goi} · trả lời bởi {r.agent_tra_loi}"
                 + (f" · đang làm bài: {r.dang_lam_bai}" if isinstance(r.dang_lam_bai, str) else "")
                 + (f" · lần hỏi thứ {int(r.lan_hoi_thu_ve_cung_cau)}" if r.lan_hoi_thu_ve_cung_cau == r.lan_hoi_thu_ve_cung_cau else ""))
        if isinstance(r.loi_ai_dang_duoc_tra_loi, str): L.append(f"> Lời bạn học AI đang được trả lời: {r.loi_ai_dang_duoc_tra_loi}")
        L.append(f"**Người học:** {r.cau_hoc_vien_viet}\n\n**AI:** {r.cau_ai_tra_loi}\n")
    # sổ
    y = nb[nb.ma_hv == h]
    L.append(f"## Sổ hiểu bài (file 07, 08): {len(y)} ý; sự kiện: {n[n.ma_hv == h].su_kien.value_counts().to_dict()}\n")
    for r in y.itertuples():
        L.append(f"- module {r.module} · ý {r.y_chinh} · chế độ {r.che_do} · nhờ nhận xét {r.so_lan_nho_nhan_xet} lần\n  - Viết: {r.hoc_vien_viet}\n  - Snoop: {r.snoop_nhan_xet}"
                 + (f"\n  - Ôn tập: {r.tra_loi_khi_on_tap} → {r.snoop_nhan_xet_on_tap}" if isinstance(r.tra_loi_khi_on_tap, str) else ""))
    open(f"{out}/ho_so_{h}.md", "w", encoding="utf-8").write("\n".join(L))
    print(h, len(x), "tin;", len(rows), "video;", len(y), "ý sổ")
