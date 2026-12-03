# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, vào Lớp học AI trên máy tính | `02_app_sessions.csv`: `logged_in` → `session_started` → `view_opened` | `thoi_diem_vn`, `thiet_bi` (computer), `man_hinh` (classroom) | **Nói được:** vào app lúc nào, bằng thiết bị gì, mở màn nào. **Không nói được:** ở lại bao lâu. `logged_out` chỉ có 75 dòng so với 1.850 `logged_in`, nên không tính được độ dài phiên. File 02 cũng chỉ ghi từ 25/09. |
| Xem video D10 khoảng 3 phút, tốc độ 1.5× | `04_video_events.csv`: `video_opened`, rồi `video_segments_flushed` mỗi lần dừng hoặc chuyển tab | `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`, `toc_do_phat` | **Nói được:** đoạn nào của video đã được phát, phát ở tốc độ nào, dừng vì lý do gì. **Có thể nói sai:** "đã phát" không có nghĩa là "đã xem". Video chạy khi người học không nhìn màn hình vẫn được ghi là đã xem. Xem ở 1.5× thì số giây video đã phát lớn hơn thời gian thật người học bỏ ra. |
| Trả lời câu hỏi bật lên giữa video (chọn C, đúng) | **Không có dấu vết** | Chỉ có gián tiếp: `tua_qua_cau_hoi` (file 04) nếu tua vượt câu hỏi, và `dang_lam_bai` (file 05) nếu nhắn AI lúc đang làm | **Không nói được:** người học chọn đáp án gì, đúng hay sai. Đây là dấu vết gần nhất với "hiểu bài", tức đúng câu sếp hỏi, nhưng data không có. |
| Hỏi Snoop "depot là gì" lúc đang làm câu hỏi | `05_tutor_chat.csv`: `kenh = video_question`, `kieu = question` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `dang_lam_bai`, `vi_tri_trong_video_giay`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào của bài, AI trả lời gì và mất bao lâu. **Không nói được:** câu trả lời có đúng không, có giúp hiểu không. Ví dụ thật: Snoop bảo "depot" là **ngoài bài giảng**, trong khi câu hỏi trên slide nói về 12 depot. Đây là từ chối nhầm, nhưng log ghi như một lượt hỏi đáp bình thường. |
| Ducky lên tiếng, tôi trả lời Ducky | `06_ai_classmate_messages.csv` (lời Ducky hiện ra) + `05_tutor_chat.csv`: `kenh = video_discussion_reply`, `kieu = reply` | File 06: `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay`. File 05: `dang_tra_loi_loi_ai_ma` (nối với `loi_ai_ma`), `cau_hoc_vien_viet` | **Nói được:** lời AI nào hiện ra, người học có trả lời lời đó không. **Có thể nói sai:** "đã hiện ra" không có nghĩa là "đã đọc". Lời nào hiện lại khi xem lại đoạn đó thì có thêm dòng mới, nên đếm số dòng file 06 sẽ thổi phồng số lần người học "gặp" bạn học AI. |
| Bôi đen câu gợi ý trên slide để hỏi | **Bỏ qua:** cả hai người học bài dạng video (slide được chiếu trong trình phát, không bôi đen được). Nếu làm được thì dấu vết sẽ nằm ở `05_tutor_chat.csv`, câu tự điền "giải thích giúp mình đoạn này trong bài giảng: …" | `cau_hoc_vien_viet` | **Có thể nói sai:** câu do nút tự điền nằm cùng cột với câu người học tự gõ, không có cột nào đánh dấu "do bấm nút". Không lọc thì người bấm nút nhiều trông như người chủ động hỏi nhiều. Khoảng 24% tin trên toàn bộ data (539/2.213) là câu tự điền; 31,8% nếu chỉ tính người học thật từ 07/10 (xem Chặng 2) |
| Viết ý chính trong Sổ hiểu bài (D05), nhờ Snoop nhận xét | `07_notebook_entries.csv` (nội dung) + `08_notebook_events.csv`: `so_hieu_bai_opened`, `so_hieu_bai_reviewed`, `so_hieu_bai_closed` | File 07: `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`. File 08: `so_giay`, `lan_nho_nhan_xet` | **Nói được:** đã viết ý nào, Snoop nhận xét gì, nhờ nhận xét mấy lần. **Không nói được:** (1) nhãn "Hiểu tốt" trên app không được lưu thành cột; (2) file 07 chỉ giữ bản cuối, không thấy người học sửa từ bản nào sang bản nào; (3) `closed` chỉ có 19 dòng so với 499 `opened`, nên thời gian mở sổ gần như không đo được. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao: phần giải thích có giúp, nhưng việc Snoop gọi đó là "ngoài bài" là sai vì câu hỏi vẫn liên quan tới phạm vi đề bài

**Sổ hiểu bài** (ảnh chụp, mỗi người trong cặp một ảnh):

| Người 1 · bài "Viết yêu cầu" | Người 2 · bài "AI là gì, vì sao giờ mới bùng nổ" |
|---|---|
| ![](./img/so-hieu-bai.png) | ![](./img/so-hieu-bai_2.png) |
| Viết ý "Thư viện kiểu lỗi" (ý 2/4 của phần). Snoop nhận xét theo hai phần: "Ý đúng" và "Gợi ý thêm" | Viết ý "AI, Machine Learning và LLM" (ý 1/3). Có thêm nút "Nghe lại từ 02:09" và tab "Bảng thẻ" |

Hai ảnh xác nhận điều đã ghi ở bản đồ dấu vết: cả hai ý đều được gắn **"Hiểu tốt"** dù Snoop vẫn có phần "Gợi ý thêm". Vậy phần "nên sửa" trong `snoop_nhan_xet` (file 07) không có nghĩa là người học chưa hiểu, và nhãn "Hiểu tốt" là thứ gần nhất với "hiểu bài" nhưng không được lưu vào data. Nút "Nghe lại" để lại dấu vết `so_hieu_bai_nghe_lai` (file 08, cột `y_chinh`, `so_giay`); tab "Bảng thẻ" để lại `so_hieu_bai_bang_the_opened`.

## Core Action Card (Bước 2)

**Core job của người học:** Trước buổi lớp ngày N, hiểu được các khái niệm chính của bài ngày N (hoặc tự học trước toàn bộ bài) để lên lớp theo kịp, không phải nghe lần đầu.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học · học nội dung ngày N trước buổi lớp ngày N · bằng video, trợ giảng AI và Sổ hiểu bài · **xong** khi với nội dung ngày N, người học vừa xem hết ít nhất một video, vừa có ít nhất một hành động tự tạo ra ý: hỏi đào sâu/trả lời AI có lý do, hoặc viết lại ý trong sổ sau nhận xét | Người học tự giải thích lại được ý chính của bài ngày N trước buổi lớp. Data không có cột "hiểu" và không có lịch buổi lớp, nên dùng tổ hợp dấu vết ở cột bên trái làm dấu vết gần nhất | Chỉ mở app hay chạy video cho đủ yêu cầu thì vẫn để lại dấu vết, nhưng người học không được gì |
| Xem video | Người học · xem một video của ngày học · tính bằng `cac_doan_da_xem` (file 04), đoạn trùng chỉ tính một lần · **xong** khi phần đã phát ≥ 80% `do_dai_giay` (file 03) | Xem xong và trả lời đúng câu hỏi bật lên. Data không lưu kết quả câu hỏi, nên gần nhất là: xem ≥ 80% và không tua vượt câu hỏi (`tua_qua_cau_hoi` ≠ 1) | `video_opened` chỉ là bấm mở. `video_ended` sinh ra cả khi tua tới cuối. Video chạy ở tab khác vẫn được ghi là "đã phát" |
| Trợ giảng AI | Người học · phản hồi lại nội dung AI về bài: hỏi tiếp để hiểu sâu hơn, hoặc trả lời bạn học AI có lý do/ví dụ · **xong** khi trong một video có ít nhất 1 tin được gắn nhãn A là `hoi_sau` hoặc `neu_y_rieng` (Chặng 3), file 05 | Sau câu trả lời của AI, người học tự nêu được ý của mình có lý do (`neu_y_rieng`) | "Gửi tin cho AI" là output. Khoảng 24% tin trên toàn bộ data (539/2.213) do app tự điền khi bấm nút, 31,8% trong phạm vi tính của Chặng 2. AI trả lời rồi chưa chắc đã đúng: ví dụ Snoop gọi "depot" là ngoài bài dù câu hỏi trên slide nói về 12 depot |
| Sổ hiểu bài | Người học · viết lại một ý chính bằng lời mình, nhờ Snoop nhận xét, rồi viết lại theo góp ý · **xong** khi `so_lan_nho_nhan_xet` ≥ 2 (file 07) | Snoop đánh giá người học đã hiểu đúng ý (app hiện "Hiểu tốt"). **Data không lưu đánh giá này**, và cả 100 nhận xét đều có phần "nên sửa" nên không suy ra được từ chữ | Mở tab sổ chỉ là thao tác: 499 lần mở nhưng chỉ có 104 ý được viết. Viết một lần rồi bỏ cũng chưa cho thấy người học đã chỉnh lại hiểu biết |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (học nội dung ngày N bằng video + một hành động tự tạo ra ý) thường xảy ra **theo đợt, mỗi khi có ngày học mới, khoảng 1–3 ngày lịch một lần**, vì người học vào app để chuẩn bị cho bài sắp học, không có lý do để vào mỗi ngày khi chưa có bài mới. Vì vậy nhịp đo hợp là **theo tuần** (mỗi tuần chứa vài ngày học), không phải **theo ngày (DAU)**: đo theo ngày sẽ đánh dấu oan người học tốt là "không quay lại" vào những ngày không có bài mới.

**Quan sát từ `04_video_events.csv`** (sự kiện `video_opened`, code ở `work/scripts/nhip.py`):
- Số người mở video vọt lên theo đợt: 173–184 người vào 09–10/11, 118 vào 16/11, 115 vào 27/11, ở giữa giảm còn 30–90 người/ngày.
- Nội dung ngày học mới bắt đầu được xem cách nhau 1–3 ngày lịch (ngày học 3 ≈ 12/11, 6 ≈ 13/11, 8 ≈ 16/11, 11 ≈ 20/11, 14–15 ≈ 27/11).
- Thứ Hai đông nhất trong tuần; giờ cao điểm 9h sáng và 22–23h đêm.
- Nhịp thật **khớp phần lớn** với dự đoán "tuần nào cũng vào, cách ngày", nhưng thêm một điều chưa đoán: mỗi ngày học vẫn được xem tiếp tới 30/11, tức có người học bù về sau, không chỉ học trước buổi lớp.

**Quan sát từ `02_app_sessions.csv`** (đã bỏ tài khoản `dev`, `labcoach-k3`; file chỉ ghi từ 25/09):
- Số người mở phiên (`session_started`) cũng lên theo cùng các đợt như file 04: 173 người ngày 09/11 (thứ Hai), 156 ngày 10/11, 68 ngày 16/11, 69 ngày 27/11. Ở giữa các đợt chỉ còn khoảng 20 người mỗi ngày. Thứ Hai và thứ Ba đông nhất, cuối tuần thưa nhất.
- Giờ mở phiên cao nhất là 9h (377/1.899 phiên); hai đỉnh nhỏ hơn lúc 14h và 22–23h. Đỉnh 9h và 14h giống giờ trong lớp hoặc giờ hành chính, gợi ý một phần người học mở app ngay trong buổi lớp chứ không chỉ học trước ở nhà.
- 90% phiên mở trên máy tính (1.703/1.899), phone 10%, tablet gần như không có: người học ngồi vào bàn để học, không phải lướt điện thoại tranh thủ mỗi ngày. Điều này cũng ủng hộ nhịp theo đợt.
- Màn hay mở nhất là Lớp học AI (`classroom`, 457 lần), Khoá học (407), Trang chủ (331).
- **Dấu vết có thể nói sai:** 294/580 người (51%) chỉ có phiên trong đúng 1 ngày, nhưng một phiên có thể kéo dài nhiều ngày nếu người học để tab mở. Đếm phiên sẽ đánh giá thấp việc quay lại, nên nhịp đo dùng số ngày có hành vi học, không dùng số phiên (xem ngã rẽ N5).
