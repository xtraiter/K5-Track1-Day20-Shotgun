# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Activation 7 ngày | % người học (đã lọc test/UAT, có ít nhất một dấu vết) hoàn thành core action của cả Preclass lần đầu trong 7 ngày kể từ dấu vết đầu tiên | 04 (`cac_doan_da_xem`) + 03 (`do_dai_giay`); 05 (`kieu`, `cau_hoc_vien_viet`); 07 (`so_lan_nho_nhan_xet`) | Outcome (dấu vết gần nhất) | Đo lúc người học lần đầu thật sự nhận giá trị, không phải lúc đăng nhập |
| 2 | Tỷ lệ xem hết video | % cặp người × video có phần đã phát (đoạn trùng tính một lần) ≥ 80% độ dài | 04 (`cac_doan_da_xem`), 03 (`do_dai_giay`) | Outcome (dấu vết gần nhất) | Metric riêng của tính năng Video; dùng phần đã phát thay vì `video_ended` |
| 3 | Tỷ lệ tin tự viết với AI | % tin gửi AI không phải câu app tự điền (bôi đen slide, "Vì sao mình chọn sai") | 05 (`cau_hoc_vien_viet`) | Output | Metric riêng của Trợ giảng AI; tách hỏi chủ động khỏi bấm nút (~24% tin là bấm nút) |
| 4 | Tỷ lệ tin đào sâu | % tin (mẫu 300 tin đã gắn nhãn) có nhãn A là `hoi_sau` hoặc `neu_y_rieng` | 05 + nhãn Chặng 3 (`labels.csv`) | Outcome (dấu vết gần nhất) | Đo "AI đã giúp người học nghĩ tiếp", không chỉ "AI đã trả lời" |
| 5 | Tỷ lệ dùng Sổ hiểu bài và viết lại | Trong người hoạt động từ 17/11: % viết ít nhất 1 ý; trong số ý đã viết: % ý có `so_lan_nho_nhan_xet` ≥ 2 | 07 (`ma_hv`, `so_lan_nho_nhan_xet`), 08 (`thoi_diem_vn`) | Output (viết) / Outcome (viết lại) | Metric riêng của Sổ hiểu bài; mẫu số chỉ tính từ ngày ra mắt cho công bằng |
| 6 | Độ rộng | % người hoạt động trong tuần dùng ít nhất 2 trong 3 tính năng | 04, 05, 08 | Output | Engagement theo góc độ rộng |
| 7 | Retention tuần | (định nghĩa đủ 6 thành phần bên dưới) | 02, 04, 05, 08 | Output (hành vi quay lại) | Nhịp tuần theo kết luận Chặng 1 |
| 8 | Tỷ lệ hỏi lại cùng câu | % tin có `lan_hoi_thu_ve_cung_cau` ≥ 1 (trong các tin có ghi cột này) | 05 (`lan_hoi_thu_ve_cung_cau`) | Chỉ số canh chừng | Nếu đội đẩy "tương tác với AI" lên mà AI trả lời kém, người học phải hỏi lại: số này sẽ tăng |

**Activation:** sự kiện bắt đầu = dấu vết hành vi đầu tiên của người học (lần đầu `video_opened`, gửi tin, hoặc mở sổ), **không** dùng `ngay_tao_tai_khoan` vì tài khoản được tạo hàng loạt khi nhập danh sách lớp · sự kiện activation = lần đầu, với cùng một ngày học, vừa xem ≥ 80% một video vừa có một hành động tự tạo ra ý (tin tự viết hoặc trả lời bạn học AI, hoặc ý trong sổ được viết lại sau nhận xét) · khung thời gian = 7 ngày (một nhịp tuần).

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
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
