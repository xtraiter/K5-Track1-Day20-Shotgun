# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Phạm vi: 591 người hoạt động (07/10–30/11, đã lọc `dev`, `labcoach-k3`, luật N1–N5 như Chặng 2).
Tính bằng `scripts/phan_nhom.py` (nhóm, bảng, độ sâu theo nhóm) và `scripts/pattern_pro.py` (kiểm pattern trên toàn bộ người hoạt động). Nhãn A của 4 pro user: `4-pro-labels.csv` (chỉ mã tin và nhãn).

## Định nghĩa nhóm

"Ngày học" = ngày có mở video, có tin **tự viết** gửi AI, hoặc có sự kiện Sổ hiểu bài (N5). "Tin tự viết" = bỏ câu app tự điền khi bấm nút **và** câu chép nguyên văn câu gợi ý slide (bài học từ Chặng 3, luật 10).

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | Không đạt "đều": < 3 ngày học **hoặc** chỉ trong 1 tuần | 341 | 57,7% |
| Học đều | ≥ 3 ngày học **và** ở ≥ 2 tuần khác nhau; không đạt điều kiện chủ động | 188 | 31,8% |
| Học chủ động (pro user) | Học đều **và** (≥ 5 tin tự viết **hoặc** ≥ 2 lần trả lời bạn học AI **hoặc** viết ≥ 1 ý trong Sổ hiểu bài) | 62 | 10,5% |

**Vì sao các ngưỡng này** (`phan_nhom.py --phan-bo`): trung vị số ngày học là 2, nên ≥ 3 ngày là nửa trên; thêm "≥ 2 tuần" để loại người dồn 3 ngày liền rồi bỏ. Ngưỡng 5 tin tự viết là phân vị 90 của người hoạt động. Trong 62 pro user: 49 người đạt nhờ tin tự viết, 20 người nhờ trả lời bạn học AI, 19 người nhờ viết sổ. 11 người **chỉ** đạt nhờ sổ.

**Tránh vòng lặp:** số ngày học, số tin tự viết, số lần trả lời AI, số ý sổ được dùng để chia nhóm. Vì vậy chúng **không** được dùng để kết luận rằng nhóm này khác nhóm kia. Ba thước đo dùng để so sánh nằm ngoài định nghĩa: tỷ lệ xem hết video, tỷ lệ tin bấm nút, và **độ sâu theo nhãn A** (mẫu 300 tin của Chặng 3).

**Đã kiểm pro user không lẫn tài khoản không phải người học:**
- Nhóm lớp của 62 người: AI20K Level 3-4 có 59 người, 3B có 2, 3A có 1. Không có `dev`, `labcoach-k3`, `(không ghi)`.
- 4 người được đọc kỹ đều thuộc AI20K Level 3-4.
- "Nhiều chỉ vì bấm nút": định nghĩa đã bỏ tin bấm nút và tin chép câu gợi ý, nên không ai vào nhóm nhờ bấm nút. Ví dụ HVFE6ABE có 29/51 tin là bấm nút nhưng vào nhóm nhờ 19 ý sổ và 22 tin tự viết.
- "Video chạy ở tab khác": định nghĩa không dùng số video xem. Riêng HV2F457E: 12/17 video chỉ phát 0–5%, một video có 258 lần chuyển tab. Người này "chủ động" hoàn toàn nhờ chat. Phần chân dung ghi rõ điều này.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video | Trợ giảng AI | Sổ hiểu bài |
|---|---|---|---|
| Ghé qua (341) | Trung vị mở 2 video, xem hết 0. **13,1%** cặp người × video được xem hết | 18,8% có tin tự viết, trung bình 0,7 tin/người; 18,9% tin là bấm nút; 1,2% từng trả lời bạn học AI | 10,9% mở sổ; 2,3% viết ≥ 1 ý |
| Học đều (188) | Trung vị mở 8, xem hết 1. **53,8%** cặp được xem hết | 26,6% có tin tự viết, trung bình 0,6 tin/người; **76,9% tin là bấm nút**; 3,2% từng trả lời bạn học AI | 25,5% mở sổ; 0% viết (do định nghĩa) |
| Học chủ động (62) | Trung vị mở 13, xem hết 5. **54,4%** cặp được xem hết | 91,9% có tin tự viết, trung bình 10,6 tin/người; **26,9% tin là bấm nút**; 50,0% từng trả lời bạn học AI | 48,4% mở sổ; 30,6% viết ≥ 1 ý |
| **Độ sâu** (nhãn A, mẫu 300 tin, ngoài định nghĩa nhóm) | | Mức 3–4 (hỏi sâu, nêu ý riêng): Ghé qua **17,0%** (47 tin) · Học đều **7,8%** (77 tin) · Học chủ động **26,2%** (122 tin) · toàn mẫu 17,7% | |

Cột in đậm là các thước đo **không** nằm trong định nghĩa nhóm. Các cột còn lại chỉ để mô tả. Ví dụ "91,9% có tin tự viết" ở Học chủ động là do định nghĩa mà ra.

## Chân dung 4 pro user

**Cách chọn:** 3 người nhiều tin tự viết nhất trong nhóm (HV2F457E 48 tin, HV2CCF09 38 tin, HVE1F2C5 31 tin), cộng người viết sổ nhiều nhất (HVFE6ABE, 19 ý, 29 lần nhờ nhận xét). Như vậy cả ba tính năng đều có người đại diện.

**Cách đọc:** dựng hồ sơ từng người bằng `scripts/ho_so_pro.py`, gồm file 02, 04, 05, 07, 08. Hồ sơ có chữ người học nên để ngoài repo. Nhãn A của 172 tin do Claude Sonnet 5.5 gắn theo **prompt v2** của Chặng 3 (khớp nhãn chốt 28/30, kappa 0,92). Bản nháp chân dung do AI viết; Người 1 đọc lại HV2F457E, HV2CCF09, Người 2 đọc lại HVE1F2C5, HVFE6ABE. Nhóm đã mở lại 27 mã tin được dẫn trong bài này để đối chiếu với file 05.

**Tiêu chí "sâu thật":** ≥ 25% tin ở mức 3 (gấp khoảng 1,5 lần mức chung 17,7%), **và** có ít nhất một lần tự đào tiếp sau khi AI trả lời (hỏi tiếp hoặc phản biện).

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A (49 / 38 / 34 / 51 tin) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2F457E | 15 ngày (10–28/11), 13 phiên, toàn máy tính; đỉnh 20h; một đợt chat liền khoảng 2,5 giờ đêm 13/11. Chỉ 4/17 video xem gần hết. Từ ngày học 6, mọi video chỉ phát 0–2% | 32/49 tin ở **giây 0.0** của video: hỏi "AI/LLM là gì", "nội dung chính buổi học", xin file, slide. Hỏi lặp nguyên văn: T01382–T01384, T01385/T01389/T01391 | coc_loc 8 · ngoai_bai 7 · bam_nut 1 · dap_ngan 1 · tu_hoi 28 · hoi_sau 3 · neu_y_rieng 1 (mức 3: 8%) | **Chỉ nhắn nhiều.** 31% tin không về bài; dùng chat thay cho xem video. Ngoại lệ duy nhất: T00997 nêu ý có lý do | Hiểu định nghĩa ngắn, không xin đáp án; không trả lời khi AI hỏi ngược (T00918, T00991) | Đúng, rõ: T01230, T00987, T01336 · Một phần: T00991 (lẫn đáp án quiz vào câu hỏi khái niệm) · **Từ chối nhầm:** T01378 nói "ngoài bài", lượt sau T01379 cùng câu lại nói bài có | Người 1 đã đọc (nháp ban đầu do AI viết) |
| HV2CCF09 | 5 ngày, 3 phiên. Học theo đợt: sáng 11/11 (9 video), khuya 12/11 và 15/11. 21/24 video xem 100%, tốc độ 1.0, không tua | 30/38 tin là **trả lời bạn học AI** (agent, đánh giá, workflow); chỉ 8 tin tự hỏi | dap_ngan 22 · tu_hoi 4 · hoi_sau 1 · neu_y_rieng 11 (mức 3: 32%) | **Chưa sâu thật.** Nêu ý có lý do khi được mời (T01004, T01428), nhưng không tự đào: sau 7 lần AI sửa "gần đúng, nhưng…", tin kế tiếp luôn ở video khác hoặc là trả lời một lời mời mới, không hỏi lại điểm bị sửa | Kiểm tra cách hiểu, không xin đáp án; không phản biện | Đúng, rõ: T00978 · Một phần: T00979 (nhảy sang đáp án quiz), T01011, T01422 · **Không nhất quán:** T01428 nói bài chưa bàn việc trả về "không biết", trái với T00978 | Người 1 đã đọc (nháp ban đầu do AI viết) |
| HVE1F2C5 | 12 ngày (09–30/11), dồn tuần đầu; đỉnh 11–12h và 17h; 6 phiên điện thoại, 4 máy tính, 1 máy tính bảng. 15/21 video ≥ 96%; dừng nhiều ở video khó (tối đa 38 lần) | Prompt (ngày học 4), agent (ngày 3), ngưỡng chất lượng (ngày 5). Hỏi dồn ở video có nhiều lần dừng | coc_loc 1 · bam_nut 3 · dap_ngan 9 · tu_hoi 6 · hoi_sau 10 · neu_y_rieng 5 (mức 3: 44%) | **Sâu thật, nhưng không đều.** Tự viết lại prompt rồi phản biện bằng tình huống (T00846, T00847); sửa cách bạn học AI định nghĩa (T00898, T00899). Sang ngày học 5 chỉ còn T01730. 7/10 tin hoi_sau là "chưa hiểu, giải thích lại" | Để hiểu: xin ví dụ 6 lần, không xin đáp án | Đúng: T00847, T00885 · **Lệch:** T01143 coi câu trả lời của người học là câu hỏi; T01725 không đưa ví dụ như được xin, lặp lại 4 lượt (T01725–T01728) · Nghi từ chối nhầm: T00976 | Người 2 đã đọc (nháp ban đầu do AI viết) |
| HVFE6ABE | 15 ngày (09–25/11), 18 phiên (16 trên máy tính); hai khung giờ: 5–9h và 22–23h. **52/57 video xem 100%**, thường 4–5 video liền một lần ngồi | Hỏi dồn ở **92–97% thời lượng video** bằng nút bôi đen câu gợi ý cuối bài (T01486, T01704, T01735); 11 lần "vì sao chọn sai" | bam_nut 29 · dap_ngan 1 · tu_hoi 12 · hoi_sau 4 · neu_y_rieng 5 (mức 3: 18%) | **Chat: chỉ nhắn nhiều** (57% bấm nút). Điểm sâu rải rác khi tự đem ví dụ riêng (T00972, T01491, T01681). **Sổ: dùng sâu nhất trong 591 người** (19 ý, 29 lần nhờ nhận xét); Snoop hay chỉ ra còn thiếu "vì sao" | Để hiểu; sau "vì sao chọn sai" không làm thử lại (T01706 → T01707 hỏi sang chuyện khác) | Đúng, rõ: T01491 · **Từ chối nhầm:** T00834 (T00832 vừa định nghĩa xong, lượt sau lại nói "chưa có căn cứ") · Gắn "ngoài bài" cho nội dung RAG: T01416 · **Lạc đề:** T00972 (đáp bằng lời chào), T01877 (đáp như chấm quiz) | Người 2 đã đọc (nháp ban đầu do AI viết) |

**Kết quả:** 1/4 người sâu thật (HVE1F2C5), 1/4 sâu ở sổ chứ không ở chat (HVFE6ABE), 2/4 chỉ nhắn nhiều hoặc chưa sâu. Gộp 172 tin của 4 người: mức 0 là 9,3%, mức 1 là 38,4%, mức 2 là 29,1%, mức 3 là 23,3%. **"Chủ động" chưa phải "sâu".**

**Chấm 20 câu trả lời của AI (5 câu/người):**
- 7/20 đúng và rõ.
- 4/20 đúng một phần.
- 4/20 lệch hoặc lạc đề.
- 5/20 từ chối nhầm, gắn "ngoài bài" nhầm, hoặc không nhất quán (3 chắc, 2 nghi).

20 câu này **được chọn để soi**, không phải mẫu ngẫu nhiên. Vì vậy không dùng làm tỷ lệ lỗi. Tỷ lệ lỗi đo trên toàn bộ người dùng nằm ở Insight 2.

## So với số đông

- **Giống số đông, không phải điểm khác biệt:**
  - Tỷ lệ xem hết video của Học chủ động (54,4%) gần bằng Học đều (53,8%).
  - Cả 4 pro user đều xem ở tốc độ 1.0 và không tua qua câu hỏi.
  - Như vậy pro user không xem video "kỹ hơn". Họ khác ở cách dùng AI và sổ.
- **Khác thật (thước đo ngoài định nghĩa):**
  - Tin ở mức 3–4: Học chủ động 26,2%, Học đều 7,8%, toàn mẫu 17,7%.
  - Học đều gần như chỉ chạm AI qua nút: 76,9% tin là bấm nút, so với 26,9% ở Học chủ động.
  - Nút là **cửa vào AI của số đông**. Nhưng tin bấm nút luôn ở mức 1.
- **Điều pro user làm mà nhóm khác ít làm:** tự đem một ví dụ hay tình huống của mình vào câu hỏi (T00847, T01004, T01491, T00997).
  - Đây là dạng tin mức 3 rõ nhất, và có ở cả 4 người.
  - Học đều có làm, nhưng ít hơn nhiều: 7,8% tin ở mức 3–4.
- **Có dạy được qua thiết kế không?** Có thể, vì người Học đều đã bấm nút sẵn. Chỉ cần nối thêm một bước "nói lại bằng ví dụ của bạn" ngay sau câu trả lời cho lượt bấm nút (xem Đề xuất).
- **Pattern cần cẩn trọng:** sau khi AI hỏi ngược, Học chủ động viết tiếp 115/185 lần (62,2%), Học đều chỉ 12/62 lần (19,4%). Một phần khác biệt này đến từ định nghĩa nhóm, vì nhóm chủ động được định nghĩa bằng tin tự viết. Vì vậy chỉ dùng để mô tả, không dùng để kết luận.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Pro user sâu nhất khi tự đem ví dụ của mình vào, nhưng dừng ngay khi bị AI sửa.**
   - Tin mức 3 rõ nhất của cả 4 người có chung một dạng: tự đem một tình huống riêng vào. T00847 (HVE1F2C5) là "lỡ bạn là nam mà prompt hiểu là người già thì sao". Ngoài ra có T01004 (HV2CCF09, hậu quả hoàn phí), T01491 (HVFE6ABE, so sánh với tin nhắn giữa người với người) và T00997 (HV2F457E).
   - Khi AI đáp "Gần đúng, nhưng…" hoặc bảo "bạn thử…", chuỗi tắt:
     - HV2CCF09: sau T01005 chuyển sang video khác (T01006). T01428 cũng không có lượt hỏi lại.
     - HVFE6ABE: sau T01706, tin kế tiếp T01707 hỏi sang khái niệm khác.
     - HVE1F2C5: ba lần xin "ví dụ" thay vì tự trả lời (T01726–T01728).
   - Trên toàn bộ người hoạt động, sau 23 lần AI sửa "Gần đúng, nhưng…", người học chỉ viết tiếp **8 lần (34,8%)**. Sau một câu hỏi ngược thông thường, tỷ lệ này là 52,3%.
   - Cỡ mẫu nhỏ (23 lần sửa, 22 lần trong số đó rơi vào pro user), nên đây là tín hiệu, chưa phải kết luận.
2. **AI tự gọi nội dung bài là "ngoài bài", kể cả khi pro user bôi đen đúng một đoạn trong bài.**
   - HVFE6ABE bôi đen câu về RNN hai lần:
     - T01486 (16/11): AI mở đầu "Phần này ngoài bài giảng".
     - T01784 (23/11): AI đáp "Câu này là câu gợi ý của bài".
   - HV2F457E hỏi cùng một câu hai lần: T01378 bị nói "ngoài bài", lượt sau T01379 lại nói bài định nghĩa nó qua sáu phần.
   - HVFE6ABE T00834: AI nói "chưa có căn cứ" ngay sau khi chính AI đã định nghĩa khái niệm đó ở T00832.
   - Đo trên toàn bộ: trước 18/11, **144/296 lượt bôi đen (48,6%)** bị trả lời "Phần này ngoài bài giảng", dù đoạn được bôi đen chắc chắn nằm trong bài. 35/59 người từng bôi đen gặp lỗi này.
   - Pro user gặp nhiều hơn: 63/162 lượt, 38,9% cả kỳ, so với Học đều 81/255, 31,8%.
   - Từ 18/11 lỗi gần như biến mất (1/127). Log không ghi lý do, có thể đã đổi prompt.
   - Khớp với điều nhóm tự gặp khi dùng thử ở Chặng 1: Snoop gọi "depot" là ngoài bài dù câu hỏi trên slide nói về 12 depot.

**Đề xuất cho sản phẩm:** dưới mỗi câu trả lời cho lượt bấm nút (bôi đen, "vì sao chọn sai") và dưới mỗi lời sửa "Gần đúng, nhưng…", hiện ô **"Thử nói lại bằng một ví dụ của bạn"**, có sẵn chữ "Ví dụ của mình là…".
- Ô này biến cửa vào mà số đông đã dùng (nút) thành kiểu tin mà pro user dùng để đạt mức 3 (ví dụ riêng).
- Đo bằng hai số:
  - % lời sửa có viết tiếp (hiện 34,8%).
  - % tin mức 3–4 của nhóm Học đều (hiện 7,8%).
- Điều kiện trước khi làm: lấy 149 câu gợi ý slide (`3-labeling/cau_goi_y_slide.txt`) làm **bộ kiểm hồi quy**. AI không được đáp "ngoài bài" cho bất kỳ câu nào trong bộ này.

**Sự kiện còn thiếu:** mỗi câu trả lời của AI cần ghi kèm **phiên bản prompt/model** và **quyết định phạm vi**: trong bài hay ngoài bài, căn cứ là đoạn nào của bài.
- Hiện tại tỷ lệ "ngoài bài" rơi từ 48,6% xuống 0,8% quanh 18/11, nhưng log không cho biết đã đổi gì.
- Vì vậy không thể biết lần đổi đó có sửa thật hay chỉ đổi câu chữ, và không phát hiện được nếu lỗi quay lại.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận: Chưa đủ chứng cứ.**
- Log không có thước đo nào về việc người học **hiểu** bài.
- AI có dấu hiệu giúp một nhóm nhỏ (10,5% người hoạt động) học sâu hơn. Vì vậy nên đầu tư tiếp **có điều kiện**: sửa chất lượng trả lời và đo kết quả hiểu bài trước khi mở rộng.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **42,3%** cặp người × video được xem hết (43,7% mở mà không phát giây nào) | Phần đã phát, gộp đoạn trùng, ≥ 80% độ dài video | 4.950 cặp người × video đã mở, của 591 người hoạt động (07/10–30/11) |
| **17,7%** tin gửi AI ở mức hỏi sâu hoặc nêu ý riêng (Học chủ động 26,2%, Học đều 7,8%) | Nhãn A là `hoi_sau` hoặc `neu_y_rieng`. Model gắn theo prompt v2, khớp nhãn người 28/30 (kappa 0,92) | Mẫu ngẫu nhiên 300 trên 2.079 tin của người hoạt động |
| **48,6%** lượt bôi đen một đoạn bài bị AI trả lời "ngoài bài giảng" (từ 18/11: 0,8%) | Câu trả lời mở đầu "Phần này ngoài bài giảng" cho tin bấm nút "giải thích giúp mình đoạn này" | 296 lượt bôi đen trước 18/11 của người hoạt động (35/59 người từng bôi đen bị ảnh hưởng) |

Đọc ba số cùng nhau:
- Hơn nửa số video mở ra không được xem hết.
- Phần lớn tương tác với AI vẫn ở mức bị động.
- Đến giữa kỳ, AI còn trả lời sai phạm vi gần nửa số lượt mà người học chủ động bôi đen để hỏi.

Có tín hiệu tốt: người dùng AI chủ động có tin ở mức sâu nhiều hơn khoảng 3 lần so với nhóm Học đều. Nhưng đây là tương quan, chưa chứng minh AI làm người học hiểu bài hơn.

**Một đề xuất cho đội sản phẩm:** chưa mở rộng AI theo số lượng tin. Trong 4 tuần tới, làm hai việc theo thứ tự:
1. Khoá chất lượng bằng bộ kiểm hồi quy 149 câu gợi ý slide (không câu nào bị đáp "ngoài bài").
2. Thêm ô "Thử nói lại bằng một ví dụ của bạn" sau mỗi câu trả lời cho lượt bấm nút.

Tiêu chí để quyết đầu tư tiếp: tin mức 3–4 của nhóm Học đều tăng rõ so với 7,8%.

**Một điều tracking còn thiếu:** **kết quả hiểu bài gắn với buổi lớp.** Cần hai thứ:
- Sự kiện trả lời câu hỏi kiểm tra (trong video hoặc đầu buổi lớp), ghi `ma_hv`, `ngay_hoc`, câu, đúng/sai, lần thử thứ mấy.
- Lịch buổi lớp của từng nhóm lớp.

Hiện log chỉ có `dang_lam_bai` trong file 05, không có đúng/sai, và không có ngày lớp. Vì vậy không thể so "học trước bằng app" với "hiểu bài khi vào lớp". Đây là lý do kết luận là "Chưa đủ chứng cứ" chứ không phải "Có".
