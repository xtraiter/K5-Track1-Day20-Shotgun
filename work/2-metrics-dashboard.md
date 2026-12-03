# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Activation 7 ngày | % người học (đã lọc test/UAT, có ít nhất một dấu vết) hoàn thành core action của cả Preclass lần đầu trong 7 ngày kể từ dấu vết đầu tiên | 04 (`cac_doan_da_xem`) + 03 (`do_dai_giay`); 05 (`kieu`, `cau_hoc_vien_viet`); 07 (`so_lan_nho_nhan_xet`) | Outcome (dấu vết gần nhất) | Đo lúc người học lần đầu thật sự nhận giá trị, không phải lúc đăng nhập |
| 2 | Tỷ lệ xem hết video | % cặp người × video có phần đã phát (đoạn trùng tính một lần) ≥ 80% độ dài | 04 (`cac_doan_da_xem`), 03 (`do_dai_giay`) | Outcome (dấu vết gần nhất) | Metric riêng của tính năng Video; dùng phần đã phát thay vì `video_ended` |
| 3 | Tỷ lệ tin tự viết với AI | % tin gửi AI không phải câu app tự điền (bôi đen slide, "Vì sao mình chọn sai") | 05 (`cau_hoc_vien_viet`) | Output | Metric riêng của Trợ giảng AI; tách hỏi chủ động khỏi bấm nút. Tỷ lệ tin bấm nút: 24,4% trên toàn bộ data (539/2.213); **31,8%** trong phạm vi tính của dashboard (526/1.656, đã lọc `dev`, từ 07/10). Chênh vì cả 526 tin bấm nút của người học thật đều sau 07/10, còn tin tháng 9 toàn là tự gõ. Từ đây trở đi dùng số 31,8% |
| 4 | Tỷ lệ tin đào sâu | % tin (mẫu 300 tin đã gắn nhãn) có nhãn A là `hoi_sau` hoặc `neu_y_rieng` | 05 + nhãn Chặng 3 (`labels.csv`) | Outcome (dấu vết gần nhất) | Đo "AI đã giúp người học nghĩ tiếp", không chỉ "AI đã trả lời" |
| 5 | Tỷ lệ dùng Sổ hiểu bài và viết lại | Trong người hoạt động từ 17/11: % viết ít nhất 1 ý; trong số ý đã viết: % ý có `so_lan_nho_nhan_xet` ≥ 2 | 07 (`ma_hv`, `so_lan_nho_nhan_xet`), 08 (`thoi_diem_vn`) | Output (viết) / Outcome (viết lại) | Metric riêng của Sổ hiểu bài; mẫu số chỉ tính từ ngày ra mắt cho công bằng |
| 6 | Độ rộng | % người hoạt động trong tuần dùng ít nhất 2 trong 3 tính năng | 04, 05, 08 | Output | Engagement theo góc độ rộng |
| 7 | Retention tuần | (định nghĩa đủ 6 thành phần bên dưới) | 02, 04, 05, 08 | Output (hành vi quay lại) | Nhịp tuần theo kết luận Chặng 1 |
| 8 | Tỷ lệ hỏi lại cùng câu | % tin có `lan_hoi_thu_ve_cung_cau` ≥ 1 (trong các tin có ghi cột này) | 05 (`lan_hoi_thu_ve_cung_cau`) | Chỉ số canh chừng | Nếu đội đẩy "tương tác với AI" lên mà AI trả lời kém, người học phải hỏi lại: số này sẽ tăng |

**Activation:** sự kiện bắt đầu = dấu vết hành vi đầu tiên của người học (lần đầu `video_opened`, gửi tin, hoặc mở sổ), **không** dùng `ngay_tao_tai_khoan` vì tài khoản được tạo hàng loạt khi nhập danh sách lớp · sự kiện activation = lần đầu, với cùng một ngày học, vừa xem ≥ 80% một video vừa có một hành động tự tạo ra ý (tin tự viết hoặc trả lời bạn học AI, hoặc ý trong sổ được viết lại sau nhận xét) · khung thời gian = 7 ngày (một nhịp tuần).

**Lưu ý · activation đang dùng bản tạm.** Core Action Card ở Chặng 1 coi "hành động tự tạo ra ý" là tin có nhãn A `hoi_sau` hoặc `neu_y_rieng`. Nhãn này chỉ có cho mẫu 300 tin ở Chặng 3, không đủ để tính cho từng người. Vì vậy con số 13,9% trên dashboard dùng **tin tự viết bất kỳ** (bỏ tin bấm nút) làm dấu vết thay thế. Bản tạm này **tính rộng hơn** core action: tin cộc lốc ("hi", "ok") cũng được tính, nên 13,9% là **mức trần**, activation thật thấp hơn. Sau Chặng 3, dùng tỷ lệ `coc_loc` và `ngoai_bai` trong mẫu để ước lượng phần cần trừ đi.

**Retention (6 thành phần):**
1. Ai: người học thật (đã lọc test, UAT, nội bộ) đã activation.
2. Mốc bắt đầu: tuần chứa ngày activation (tuần 0).
3. Hành vi tính là quay lại: có ít nhất một ngày trong tuần đó có `video_opened`, tin tự viết gửi AI, hoặc thao tác trong sổ. Chỉ đăng nhập không tính.
4. Nhịp: tuần (theo kết luận nhịp Chặng 1).
5. Kỳ đo: tuần 1, tuần 2, tuần 3 sau tuần 0.
6. Mẫu số: số người activation trong cùng tuần 0 (theo nhóm tuần bắt đầu), chỉ tính những nhóm đã đủ thời gian để quan sát tới kỳ đó trước 30/11.

**North Star:** số cặp người × ngày học được "học thật" mỗi tuần (người đó xem ≥ 80% ít nhất 1 video của ngày N **và** có ít nhất 1 hành động tự tạo ra ý cho ngày N) · **Chỉ báo sớm:** % người mới đạt activation trong 7 ngày · **Chỉ số canh chừng:** tỷ lệ hỏi lại cùng câu (metric 8), kèm tỷ lệ tua vượt câu hỏi giữa video.

## Ba giả thuyết
1. Người học **trả lời bạn học AI** ít nhất một lần thì **xem hết video** nhiều hơn, vì bị hỏi ngược khiến họ chú ý tới nội dung hơn.
2. Người học **tự gõ câu hỏi** (không chỉ bấm nút) thì **quay lại tuần sau** nhiều hơn, vì họ đang chủ động học chứ không chỉ làm cho đủ.
3. Sau 17/11, người học **viết ít nhất một ý trong Sổ hiểu bài** thì **quay lại tuần sau** nhiều hơn người không viết, vì viết lại bằng lời mình giúp họ thấy giá trị rõ hơn. (Lưu ý: người chăm vốn đã hay viết sổ, nên khác biệt không hẳn do sổ gây ra.)

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

- **Bỏ `dev`** (5 tài khoản, 3 có dấu vết): tên nhóm không phải lớp học; bắt đầu từ 16/09 lúc 00:35, trước mọi lớp; hỏi kiểu thử hệ thống (T00003, T00063, T00066). Hai tài khoản dev đứng thứ 1 và thứ 4 trong top nhắn AI: không lọc thì sẽ bị nhận nhầm là pro user.
- **Bỏ `labcoach-k3`** (21 tài khoản): tài khoản coach, không có dấu vết nào.
- **Giữ `(không ghi)`** (53 tài khoản, 9 có dấu vết): tin nhắn là hỏi bài thật (T00465, T00528), dùng 1–3 ngày, giống người học hơn là tài khoản test.
- **Số đổi:** tài khoản 2.115 → 2.089; có dấu vết 686 → 683; tin gửi AI 2.213 → 2.079 (−134 tin, −6%, chỉ từ 3 tài khoản dev); tin/người nhắn AI 7,4 → 7,0; % người hoạt động có nhắn AI 43,6% → 43,5% (gần như không đổi). Kết luận: tài khoản test làm méo số đếm và danh sách người dùng nhiều nhất, ít làm méo tỷ lệ.
- **Tài khoản chưa từng dùng:** 1.429/2.115 (68%) không có dấu vết nào (gần hết 2A, 2B, AI20K Level 2). Không dùng tổng tài khoản làm mẫu số cho các tỷ lệ hành vi.
- **Lưu ý:** data gồm hai khoá: lớp 3A, 3B (K4) học từ giữa tháng 9 đến tháng 10, và AI20K học từ 05/11. Cùng `ngay_hoc` nhưng là hai đợt học khác nhau.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev` + `labcoach-k3`, giữ `(không ghi)` | 683 người có dấu vết · 2.079 tin AI | (a) Không lọc · (b) Bỏ thêm `(không ghi)` | (a) 686 · 2.213 tin · (b) 674 · 2.049 tin | dev là tài khoản đội sản phẩm (tên nhóm, bắt đầu trước mọi lớp, hỏi kiểu thử máy); (không ghi) có hành vi như người học thật nên giữ |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Có hành vi học (mở/xem video ở 04, gửi tin AI ở 05, thao tác sổ ở 08) trong 07/10–30/11, khoảng mọi file hành vi đều có ghi; không tính chỉ đăng nhập (02) hay chỉ được bạn học AI nhắn (06); người chỉ có chat mà không có phiên vẫn tính | 591 người · 99,8% có mở video · 35,2% có nhắn AI | (A) Có dấu vết ở bất kỳ file nào, toàn bộ 10/09–30/11 | 683 người · 86,5% có mở video · 43,5% có nhắn AI | File 04 chỉ ghi từ 06/10: tính cả tháng 9 thì 13,5% "người hoạt động" không có video vì log chưa ghi chứ không phải vì họ không xem, và tỷ lệ dùng AI bị thổi lên ~8 điểm. 02 chỉ là đăng nhập (13 người chỉ đăng nhập), 06 là AI tự nói, đều không phải hành vi học. 75 người có chat mà không có phiên vẫn tính vì 02 chỉ ghi từ 25/09 |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Đơn vị = cặp người × video; xem hết = phần đã phát (gộp đoạn trùng, mỗi giây tính một lần, từ `cac_doan_da_xem`) ≥ 80% `do_dai_giay`; bỏ 31 cặp thuộc 6 video không có độ dài | 42,3% cặp (4.950 cặp); 35,4% người hoạt động xem hết ≥ 1 video | (a) Có `video_ended` · (b) Đơn vị = mỗi lần mở video · (c) Cộng thẳng các đoạn | (a) 40,0% · (b) 23,2% · (c) 43,3%, có 947 cặp vượt 100% | `video_ended` sinh ra khi tua tới cuối: HV492A32 tua 0→462 giây trong 11 giây, phát thật 4 giây (0,9%) vẫn có `video_ended`; 90 cặp ended nhưng phát < 80%. Mỗi lần mở chỉ xem một khúc nên tính theo lần mở đánh giá thấp. Cộng thẳng ra số > 100% vô nghĩa. Ngưỡng 50%/80%/90% cho 45,6%/42,3%/41,1%: người học hoặc xem gần hết hoặc bỏ sớm, nên 80% ổn định |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Dùng = viết ≥ 1 ý (file 07); mẫu số = người hoạt động từ 17/11 (311 người) | 8,7% (27/311); 35,9% ý được viết lại sau nhận xét | (a) Dùng = mở tab sổ · (b) Mẫu số = tổng tài khoản · (c) Mẫu số = người hoạt động toàn kỳ | (a) 37,0% (115/311) · (b) 1,3% · (c) 4,6% | Mở tab là thao tác, viết mới là core action của sổ. Người hoạt động trước 17/11 chưa thấy tính năng, chia cho họ là không công bằng với tính năng mới. Cùng tính năng, đổi tử/mẫu số cho kết quả chênh gần 30 lần (1,3%–37,0%) |
| N5 | Thế nào là quay lại | Đếm số ngày có hành vi học (mở video, tin tự viết, thao tác sổ) | ≥ 2 ngày: 65,5%; retention tuần 1/2/3: 67,1% / 60,0% / 42,9% | Đếm số phiên `session_started` (file 02) | ≥ 2 phiên: 55,7%; retention tuần 1/2/3: 50,0% / 31,7% / 21,4% | Một phiên có thể kéo dài nhiều ngày (mở app rồi để tab): 225 người có số ngày học nhiều hơn số phiên, 16 người có học mà 0 phiên. Đếm phiên đánh giá thấp quay lại 17–28 điểm. Tuần 3 chỉ có 14 người, chưa đủ để kết luận |

## Kiểm tay 10 cặp người × video (Bước 4)
Mẫu: 10 cặp lấy ngẫu nhiên từ `work/scripts/cap_nguoi_video.csv` (`random_state=20`, code `work/scripts/kiemtay.py`). Đọc dấu vết trước, kết luận, rồi mới xem kết quả luật.

| # | Cặp (ma_hv × video) | Đoạn đã xem (gộp trùng) | Kết luận của tôi | Lý do (ngắn) | Kết quả luật | Khớp? |
|---|---|---|---|---|---|---|
| 1 | HV3F24B0 × d01-r1-v05 | không có (0%) | Không | Chỉ mở video | Không | ✓ |
| 2 | HV913733 × d01-r1-v01 | 0–207,5 (60%) | Không | Xem tới 88,9, tua về 0 xem lại tới 207,5 rồi chuyển tab bỏ | Không | ✓ |
| 3 | HV62EE78 × d01-r1-v01 | 0–5,4 (2%) | Không | Mở lại sau 9 ngày nhưng không xem thêm | Không | ✓ |
| 4 | HV3AF2B4 × d05-v01-… | không có (0%) | Không | Chỉ mở video | Không | ✓ |
| 5 | HV2FBEA3 × d11-r1-v06 | 0–190,1 (100%) | Xem hết | Liền mạch tới `ended`; nhưng 110 giây video phát trong 83 giây thực dù `toc_do_phat = 1.0` | Xem hết | ✓ |
| 6 | HV372AC3 × d02-r2-v05 | 0–223,8 (100%) | Xem hết | Liền mạch, dừng 5 lần, tới `ended` | Xem hết | ✓ |
| 7 | HVAB72D7 × d06-r1-v05 | 0–202,6 (100%) | Xem hết | Tua lùi 6 lần xem lại các khúc, tới `ended`; cộng thẳng sẽ > 100% | Xem hết | ✓ |
| 8 | HV07B86D × d01-r1-v01 | không có (0%) | Không | Chỉ mở video | Không | ✓ |
| 9 | HVFA5331 × d14-r1-v05 | 0–154,8 (100%) | Xem hết | Xem tới 104,7, tua về 0 xem lại, rồi xem tiếp tới `ended` | Xem hết | ✓ |
| 10 | HVC058DE × d04-r3-v02 | 0–188,3 (100%) | Xem hết | Chuyển tab 10 phút rồi quay lại xem liền mạch, dừng 9 lần | Xem hết | ✓ |

**Khớp 10/10.** Những trường hợp lệch và vì sao: không có cặp lệch, nhưng kết quả này **chưa đủ mạnh**:
- Mẫu ngẫu nhiên toàn là ca dễ (0% hoặc 100%), vì phân bố tỷ lệ xem có hai đỉnh (N3: ngưỡng 50%/80%/90% chỉ đổi 45,6%/42,3%/41,1%). Không cặp nào rơi vào vùng khó 60–85% hay "ended nhờ tua". Ca khó đã kiểm riêng ở N3: HV492A32 tua tới cuối trong 11 giây, phát thật 4 giây vẫn có `video_ended`; luật phần đã phát xử lý đúng (0,9% → không xem hết).
- **Phát hiện về data:** ở cặp 5 (và cặp 7), số giây video đã phát lớn hơn thời gian thực trôi qua dù `toc_do_phat = 1.0`: cột tốc độ có thể không phản ánh đúng tốc độ thật. Luật tính theo giây của video nên không bị ảnh hưởng, nhưng không dùng được cột này để đo "thời gian học thật".
- Luật không phân biệt được video chạy khi người học không nhìn (cặp 2, 9, 10 có `hidden`): đây là giới hạn của dấu vết, không phải của luật.

## Đối chiếu với AI (Bước 4)
Công cụ: Gemini, chế độ không dùng dữ liệu để huấn luyện. Đưa file zip data, hỏi đúng hai câu, không giải thích gì thêm. AI tự viết và chạy code pandas.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):

<details><summary>Bấm để xem nguyên văn</summary>


```

Do dữ liệu gốc không gắn nhãn sẵn, tỷ lệ phần trăm phụ thuộc vào **luật định nghĩa hành vi** và **mẫu số người học** được chọn:

* **Tổng tài khoản (`01_learners.csv`):** **2.115** người học (phần lớn được tạo hàng loạt theo danh sách lớp).
* **Người học có hoạt động thực tế (trên bất kỳ file log nào):** **686** người học (trong đó **594** người có mở video trong `04_video_events.csv`).



---

### 1. Tỷ lệ người học xem hết video

Tùy cách định nghĩa "xem hết" (trình phát chạm giây cuối `video_ended` hay tổng thời lượng thực xem không trùng lặp từ `cac_doan_da_xem` đạt ngưỡng so với `do_dai_giay` ở `03_videos.csv`):

| Cách định nghĩa "xem hết video" | Số người học | % trên 2.115 tài khoản | % trên 686 HV hoạt động | % trên 594 HV mở video |
| --- | --- | --- | --- | --- |
| **Xem hết ≥ 1 video** (có sự kiện `video_ended`) | **214** | **10,12%** | **31,20%** | **36,03%** |
| **Xem hết ≥ 1 video** (thời lượng thực xem ≥ 90%) | **199** | **9,41%** | **29,01%** | **33,50%** |
| **Xem hết ≥ 1 video** (thời lượng thực xem ≥ 80%) | **211** | **9,98%** | **30,76%** | **35,52%** |
| **Xem hết ≥ 1 video** (`video_ended` **và** thực xem ≥ 90%) | **194** | **9,17%** | **28,28%** | **32,66%** |
| **Xem hết tất cả video đã mở** (theo `video_ended`) | **5** | **0,24%** | **0,73%** | **0,84%** |

* **Nếu tính theo lượt mở video (cặp người học – video):** Trong tổng số **5.063** lượt mở video duy nhất, có **2.001** lượt ghi nhận `video_ended` (**39,52%**) và **2.040** lượt có thời lượng thực xem ≥ 90% (**40,29%**).


* **Lưu ý dữ liệu:** File `04_video_events.csv` bắt đầu ghi từ **06/10/2026**, và có 6 video trong `03_videos.csv` (ứng với 33 cặp người học – video) bị trống `do_dai_giay`.



---

### 2. Tỷ lệ người học dùng trợ giảng AI

Tính trên tương tác chủ động qua khung chat (`05_tutor_chat.csv`, ghi từ **16/09/2026**) và tính năng nhờ Snoop nhận xét trong Sổ hiểu bài (`07_notebook_entries.csv` / `08_notebook_events.csv`, ghi từ **17/11/2026**):

| Phạm vi tương tác trợ giảng AI | Số người học | % trên 2.115 tài khoản | % trên 686 HV hoạt động | % trên 594 HV mở video |
| --- | --- | --- | --- | --- |
| **Gửi ≥ 1 tin trong `05_tutor_chat.csv**` (hỏi Snoop, trả lời hoặc `@tên` bạn học AI) | **299** | **14,14%** | **43,59%** | **50,34%** |
| **Được Trợ giảng Snoop trả lời** (`agent_tra_loi == 'Trợ giảng Snoop'`) | **293** | **13,85%** | **42,71%** | **49,33%** |
| **Chủ động đặt câu hỏi** (`kieu == 'question'`) | **290** | **13,71%** | **42,27%** | **48,82%** |
| **Chat AI (file 05) HOẶC nhờ Snoop nhận xét Sổ hiểu bài (file 07/08)** | **302** | **14,28%** | **44,02%** | **50,84%** |
| **Chỉ tương tác với bạn học AI** (`reply` / `mention` trong file 05) | **92** | **4,35%** | **13,41%** | **15,49%** |

* **Hiển thị thụ động:** Có **401** người học (**18,96%** trên 2.115 tài khoản; **58,45%** trên 686 HV hoạt động) từng thấy lời thoại tự động của bạn học AI bật lên trên màn hình (`06_ai_classmate_messages.csv`), nhưng chỉ một phần trong số đó phản hồi lại trong `05_tutor_chat.csv`.

</details>

- **Số của chúng tôi:** 42,3% cặp người × video xem hết (2.096/4.950); 35,4% người hoạt động có mở video xem hết ≥ 1 video (209/590; 1 trong 591 người hoạt động không mở video nào).
- **Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:**
  - Số theo cặp gần nhau (AI 40,3% với ngưỡng 90%, chúng tôi 42,3% với ngưỡng 80%): cả hai gộp đoạn trùng đúng cách.
  - AI **không lọc** tài khoản `dev`, và mẫu số 686 lấy dấu vết ở mọi file trong toàn kỳ, gồm cả người chỉ đăng nhập và người chỉ học trước 06/10 khi file video chưa ghi. Vì vậy % người xem hết của AI (31,2%) thấp hơn chúng tôi (35,4%): mẫu số có những người không thể có dấu vết video.
  - AI có số `video_ended` là 2.001 cặp và số "ended **và** ≥ 80%" là 1.898 cặp, nhưng **không nhận ra phần chênh**: khoảng 100 cặp có `video_ended` mà không xem hết, vì tua tới cuối (ví dụ HV492A32 phát thật 4 giây).
  - AI gọi 5.063 là "lượt mở video" nhưng đó là số cặp người × video; số lần mở thật là 10.082. Đây đúng là chỗ lẫn đơn vị ở ngã rẽ N3.
  - AI đưa 5 định nghĩa × 3 mẫu số mà **không chọn**, nên không trả lời được câu hỏi.
  - **Bên đúng hơn: chúng tôi**, theo 3 tiêu chí: (1) chỉ tính người học thật; (2) tử số và mẫu số cùng nhóm người, cùng khoảng thời gian; (3) có một con số, một luật, và lý do cho từng lựa chọn.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI: xem phần nguyên văn ở trên (AI chọn số nổi bật là 43,59% = 299/686).
- **Số của chúng tôi:** 30,1% người hoạt động có ≥ 1 tin **tự viết** gửi AI (178/591). Nếu tính cả tin bấm nút: 35,2%.
- **Khác ở đâu, vì sao:** từ 43,6% của AI xuống 30,1% của chúng tôi qua hai bước:
  - **43,6% → 35,2%:** lọc `dev` (bỏ 134 tin) và chỉ tính người hoạt động từ 07/10 (N1, N2). Mẫu số của AI có người chỉ chat trong tháng 9 nhưng không có hành vi nào khác được ghi.
  - **35,2% → 30,1%:** bỏ tin app tự điền khi bấm nút (31,8% số tin). AI coi `kieu = question` là "chủ động đặt câu hỏi", nhưng câu bấm nút cũng có `kieu = question`. AI không đọc phần mô tả data về hai câu tự điền.
  - AI gộp "nhờ Snoop nhận xét trong sổ" vào "dùng trợ giảng AI": chúng tôi tách ra vì đó là một tính năng khác (đo ở thẻ Sổ hiểu bài).
  - AI ghi "Chỉ tương tác với bạn học AI" cho 92 người, nhưng code của nó đếm người có **ít nhất một** tin reply hoặc mention, không phải "chỉ".
  - Bài học: AI ra số nhanh và tính toán đúng, nhưng **không tự chọn** được ở các ngã rẽ, và **không bắt được bẫy** nằm trong ý nghĩa của data (câu bấm nút, `video_ended` do tua, tài khoản dev).
## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** `dashboard/dashboard.html` (mở bằng trình duyệt, di chuột xem số), số tổng hợp ở `dashboard/tong_hop.json`, tính bằng `scripts/tong_hop.py`. Phạm vi: 591 người hoạt động, 07/10–30/11, đã lọc `dev` và `labcoach-k3`.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome | So với |
|---|---|---|---|---|---|
| Activation 7 ngày | 13,9% (82) | Trong 7 ngày từ dấu vết đầu tiên, lần đầu vừa xem ≥ 80% một video vừa có một hành động tự tạo ý cho cùng ngày học | 591 người hoạt động | Outcome | AI20K 15,6% · K4 3,6% (video K4 trước 06/10 không được ghi) |
| Xem hết video | 42,3% | Cặp người × video có phần đã phát (gộp đoạn trùng) ≥ 80% độ dài | 4.950 cặp người × video | Outcome | Trước 17/11: 39,2% → từ 17/11: 49,0% |
| Retention tuần 1 | 67,1% (51) | Người đã activation có ≥ 1 ngày học trong tuần thứ 1 sau tuần activation | 76 người activation đủ thời gian quan sát | Output | Tuần 2: 60,0% (60 người) · Tuần 3: 42,9% (chỉ 14 người) |
| Tự hỏi trợ giảng AI | 30,1% (178) | Người có ≥ 1 tin tự viết gửi AI, không tính tin app tự điền khi bấm nút (31,8% số tin) | 591 người hoạt động | Output | Trước 17/11: 23,1% → từ 17/11: 26,4% |
| Viết trong Sổ hiểu bài | 8,7% (27) | Người viết ≥ 1 ý chính trong sổ (mở tab không tính) | 311 người hoạt động từ 17/11 | Outcome | Mở tab sổ: 37,0% · 35,9% ý được viết lại sau nhận xét |
| Hỏi lại cùng một câu (canh chừng) | 26,9% (59) | Tin hỏi lại về cùng câu hay bước (lần ≥ 2) khi đang làm bài | 219 tin có ghi cột này | Chỉ số canh chừng | Trước 17/11: 24,0% → từ 17/11: 29,4% |

**Thẻ "Tự hỏi trợ giảng AI"** không tính tin bấm nút (`bam_nut`). Nếu tính cả tin bấm nút thì là 35,2%.

### B. Theo tính năng
- **Video:** 43,7% cặp người × video mở mà không phát giây nào; thêm ~6 điểm bỏ trong 10% đầu; từ 10% đến 90% đường gần phẳng (50,7% → 43,1%). Người học bỏ ngay từ đầu, không bỏ giữa chừng.
- **Trợ giảng AI:** tin dồn ở phút 0–1 và phút 2–4 của bài (306 tin phút đầu, 352 tin phút thứ 3); ngày học về sau càng ít tin; 31,8% số tin là bấm nút.
- **Sổ hiểu bài:** từ 17/11 mỗi ngày 4–11 người mở sổ nhưng chỉ 0–2 người viết; riêng 27/11 vọt lên 45 người mở, 9 người viết, 7 người viết lại.

### C. Phân nhóm người dùng

Định nghĩa chi tiết và kiểm tra tài khoản test ở `4-segments.md`; tính bằng `scripts/phan_nhom.py` (số ở `dashboard/phan_nhom.json`).

| Nhóm | Số người (% / 591) | Xem hết (cặp người × video) | % tin là bấm nút | Có trả lời bạn học AI | Viết sổ | Tin mức 3–4 (mẫu 300) |
|---|---|---|---|---|---|---|
| Ghé qua: < 3 ngày học hoặc chỉ 1 tuần | 341 (57,7%) | 13,1% | 18,9% | 1,2% | 2,3% | 17,0% (47 tin) |
| Học đều: ≥ 3 ngày, ≥ 2 tuần | 188 (31,8%) | 53,8% | 76,9% | 3,2% | 0% | 7,8% (77 tin) |
| Học chủ động: Học đều + (≥ 5 tin tự viết, hoặc ≥ 2 lần trả lời AI, hoặc ≥ 1 ý sổ) | 62 (10,5%) | 54,4% | 26,9% | 50,0% | 30,6% | 26,2% (122 tin) |

- Biểu đồ mới trên dashboard: thanh chồng **4 mức hoạt động** (0 không về bài, 1 bị động, 2 tự hỏi, 3–4 đào sâu hoặc nêu ý), cho toàn mẫu 300 tin và từng nhóm. Đây là bước 7 của Chặng 3: đưa nhãn lên dashboard.
- Định nghĩa thẻ "Tự hỏi trợ giảng AI" được sửa: thẻ **vẫn tính** tin cộc lốc và tin chép câu gợi ý slide, nên 30,1% là mức trần (Chặng 3: 25,6% tin không phải bấm nút là `coc_loc` hoặc `ngoai_bai`).
- Đọc nhanh:
  - Hai nhóm "đều" xem hết video như nhau (khoảng 54%). Khác nhau ở **độ sâu** khi hỏi AI: 26,2% so với 7,8%.
  - Nhóm Học đều chạm AI gần như chỉ qua nút bấm (76,9%).

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | 43,7% cặp người × video **mở mà không phát giây nào**, nhưng ai qua được 10% đầu thì phần lớn xem hết (đường phẳng từ 10% tới 90%) | Người học mở video để xem lướt danh sách bài; hoặc `video_opened` được ghi khi trang tự tải video, không phải khi người học bấm | Kiểm với đội kỹ thuật: `video_opened` sinh ra lúc nào. Nếu là hành vi thật, thử thêm một câu tóm tắt "bài này giúp bạn làm được gì" ở đầu video để kéo người học qua 10% đầu |
| 2 | Người **tự gõ ≥ 1 câu hỏi** cho AI có mở video ở ≥ 2 tuần: **69,7%** (178 người), so với 42,1% (413 người) ở người không tự gõ. Kiểm **giả thuyết 2: đúng hướng** | Người tự hỏi đang học chủ động; nhưng cũng có thể người vốn chăm thì vừa hỏi nhiều vừa quay lại nhiều (tương quan, chưa phải nhân quả) | So trong cùng nhóm có mức xem video tuần đầu giống nhau; thử gợi ý câu hỏi mở thay cho nút tự điền (hiện 31,8% tin là bấm nút). Canh chỉ số hỏi lại cùng câu, đang tăng 24,0% → 29,4% sau 17/11 |
| 3 | Từ 17/11, **37,0% mở sổ nhưng chỉ 8,7% viết**; ngày 27/11 vọt lên 45 người mở. Người viết sổ có mở video ≥ 2 ngày: 74,1% so với 59,2%. Kiểm **giả thuyết 3: chưa đủ data** | Chỉ 27 người viết, mới có 2 tuần; người chăm vốn hay viết sổ; 27/11 có thể do lớp nhắc | Hỏi đội lớp có nhắc dùng sổ ngày 27/11 không; theo dõi thêm 2–3 tuần; **lưu đánh giá "Hiểu tốt" của Snoop thành một cột** để đo outcome thật |

Giả thuyết ở Bước 1 được kiểm: **H1 đúng hướng** (trả lời bạn học AI: 58,0% cặp xem hết so với 39,8%, nhưng chỉ 41 người); **H2 đúng hướng** (69,7% so với 42,1%, là tương quan); **H3 chưa đủ data** (27 người).

**Vì sao H2, H3 không dùng metric Retention tuần (metric 7):** retention chỉ tính trên 76 người đã activation và đủ thời gian quan sát, nên chia theo nhóm "có / không tự hỏi" thì mỗi nhóm quá ít người. H2 vì vậy dùng "có mở video ở ≥ 2 tuần khác nhau" trên cả 591 người hoạt động. H3 dùng "mở video ≥ 2 ngày từ 17/11", vì sổ mới có 2 tuần nên đếm theo tuần không đủ kỳ.

**Giới hạn của H2:** người hoạt động càng nhiều tuần thì càng có nhiều dịp gõ câu hỏi. Vì vậy có thể chính việc quay lại làm tăng khả năng tự hỏi, chứ không phải tự hỏi làm người học quay lại. Muốn tách hai chiều này, chỉ xét tin tự viết trong **tuần đầu** của mỗi người, rồi so tỷ lệ có mở video ở các tuần **sau** đó.
