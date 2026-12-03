# **Từ điển data Preclass · lab ngày 20**

Data gốc của **Preclass**, nền tảng học trước buổi lớp có trợ giảng AI, từ 10/09 đến 30/11/2026. Mỗi dòng là một **dấu vết** hệ thống ghi lại khi người học làm một việc. Không có cột nào được tính sẵn, cũng không có nhãn đánh giá: phân loại và tổng hợp là việc của bạn.

Data chỉ gồm ba tính năng:

| Tính năng | Người học làm gì trên app | File |
| :---- | :---- | :---- |
| **Xem video bài giảng** | Mở video, xem, dừng, tua, chuyển tab, xem tới cuối | 03, 04 |
| **Trợ giảng AI** | Hỏi trợ giảng Snoop; bạn học AI (Ducky, Naveen, Cụt, Dino) tự lên tiếng theo mốc video, có khi hỏi ngược; người học trả lời họ hoặc gọi @tên | 05, 06 |
| **Sổ hiểu bài** (ra mắt **17/11/2026**) | Viết lại ý chính của bài bằng lời mình, nhờ Snoop nhận xét, nghe lại đoạn giảng, ôn lại | 07, 08 |

Thêm hai file nền: 01\_learners.csv (ai) và 02\_app\_sessions.csv (vào app khi nào, bằng thiết bị gì, mở màn nào).

**Quy ước chung**

* ma\_hv: mã giả của người học, dạng HV3F9A2C. Cùng người thì cùng mã ở mọi file.  
* Thời gian đã đổi sang giờ Việt Nam, dạng YYYY-MM-DD HH:MM:SS.  
* ngay\_hoc: ngày học thứ mấy của khoá (1–28).  
* Ô trống: hệ thống không ghi giá trị đó ở dòng này.  
* Mỗi file bắt đầu ghi một ngày khác nhau (giờ Việt Nam): 05 chat từ 16/09, 02 từ 25/09, 04 từ 06/10, 06 từ 07/10, 08 từ 17/11 (ngày Sổ hiểu bài ra mắt). Vài cột trong file 05 lấy từ sự kiện nên chỉ có từ 23/09.  
* ngay\_tao\_tai\_khoan: phần lớn tài khoản được tạo hàng loạt khi nhập danh sách lớp (hơn 1.000 tài khoản cùng ngày 05/11, gần 1.000 cùng ngày 10/09). Đây không phải ngày người học bắt đầu dùng.

## **01\_learners.csv · một dòng là một tài khoản (2.115)**

| Cột | Nghĩa |
| :---- | :---- |
| nhom\_lop | Nhóm lớp hoặc nhóm tài khoản, ghi nguyên như trong hệ thống (ví dụ AI20K Level 3-4, 3A). Trống thì ghi (không ghi) |
| khoa | K4, L2-L3, hoặc trống |
| ngay\_tao\_tai\_khoan | Ngày tạo tài khoản |

## **02\_app\_sessions.csv · một dòng là một lần vào app (5.560)**

| Cột | Nghĩa |
| :---- | :---- |
| su\_kien | logged\_in đăng nhập · logged\_out đăng xuất · session\_started mở một phiên dùng app · view\_opened mở một màn |
| thiet\_bi | Với session\_started: computer, phone, tablet |
| man\_hinh | Với view\_opened: home Trang chủ · courses Khoá học · classroom Lớp học AI · review-track · feedback Phản hồi · sandbox Bàn thử prompt · assessment · progress |

## **03\_videos.csv · danh mục video (130)**

video (mã video), ngay\_hoc, bai, do\_dai\_giay. Đây là thông tin sản phẩm, không phải hành vi. 6 video không có độ dài (do\_dai\_giay trống).

## **04\_video\_events.csv · một dòng là một dấu vết của trình phát video (47.673)**

| su\_kien | Ghi khi | Các cột có giá trị |
| :---- | :---- | :---- |
| video\_opened | Mở video | mo\_tu\_giay: bắt đầu phát từ giây nào (xem tiếp chỗ cũ thì lớn hơn 0\) |
| video\_segments\_flushed | Trình phát gửi định kỳ những đoạn vừa phát, mỗi khi người học dừng, chuyển tab, rời trang hoặc video hết | cac\_doan\_da\_xem: các đoạn đã phát kể từ lần gửi trước, dạng bắt\_đầu-kết\_thúc (giây), cách nhau bằng ; · ly\_do\_ghi: pause dừng, hidden chuyển tab hay thu nhỏ, unmount rời trang, ended hết video · so\_lan\_dung, so\_lan\_chuyen\_tab, toc\_do\_phat (1 \= bình thường) |
| video\_seeked | Tua | tua\_tu\_giay, tua\_den\_giay; tua\_qua\_cau\_hoi \= 1 nếu tua vượt qua một câu hỏi bật lên giữa video |
| video\_ended | Video chạy tới giây cuối | — |

Muốn biết một người đã xem bao nhiêu phần của một video thì cộng các đoạn trong cac\_doan\_da\_xem (đoạn trùng chỉ tính một lần), rồi chia cho do\_dai\_giay ở file 03\. Nhiều dòng video\_segments\_flushed có cac\_doan\_da\_xem trống: lần gửi đó không có đoạn mới.

## **05\_tutor\_chat.csv · một dòng là một tin người học gửi AI, kèm câu AI trả lời (2.213)**

| Cột | Nghĩa |
| :---- | :---- |
| ma\_tin | Mã tin, dạng T00001 |
| video, vi\_tri\_trong\_video\_giay | Người học đang ở bài giảng nào, giây thứ mấy khi gửi. **Lưu ý:** cột video ở file này ghi tên bản lời giảng (dạng Day04/d04-r2-v01.txt), **không trùng** mã video ở file 03, 04\. Muốn nối thì nối theo ngay\_hoc |
| kenh | video\_question hỏi trong khung trao đổi dưới video · video\_discussion\_reply trả lời một lời của bạn học AI · session\_question hỏi trong buổi lớp ảo (bản cũ) |
| kieu | question hỏi · reply trả lời một lời của AI · mention gõ @tên gọi một bạn học AI |
| agent\_duoc\_goi, agent\_tra\_loi | Agent người học nhắn tới; agent thực sự trả lời |
| dang\_tra\_loi\_loi\_ai\_ma | Với tin trả lời: mã lời AI đang được trả lời, nối với loi\_ai\_ma ở file 06\. Chỉ có từ 23/09 |
| loi\_ai\_dang\_duoc\_tra\_loi | Với tin trả lời: nguyên văn lời AI đó |
| cau\_hoc\_vien\_viet | **Nguyên văn câu người học viết** (tên, email, số điện thoại, link đã thay bằng \[TÊN\], \[EMAIL\], \[SĐT\], \[LINK\]) |
| cau\_ai\_tra\_loi | Nguyên văn câu AI trả lời |
| dang\_lam\_bai | Khi người học hỏi lúc đang làm một câu hỏi hay mini lab: chua\_lam, dang\_do, da\_lam, lab\_chua\_nop… |
| lan\_hoi\_thu\_ve\_cung\_cau | Lần thứ mấy hỏi về cùng câu hay cùng bước. Chỉ có khi đang làm bài, nên phần lớn dòng để trống |
| do\_tre\_ms | AI trả lời mất bao lâu (mili giây). Chỉ có từ 23/09 |

Hai câu do app tự điền khi người học bấm nút: bôi đen chữ trên slide sinh ra câu "giải thích giúp mình đoạn này trong bài giảng: …"; nút sau câu trả lời sai sinh ra "Vì sao mình chọn sai câu này?".

Các agent: **Trợ giảng Snoop** trả lời câu hỏi. **Ducky Hay Hỏi** và **Naveen Thinking** hay hỏi ngược người học. **Cụt Tinh Nghịch** chêm lời. **Dino Thích Viết** ghi chú.

## **06\_ai\_classmate\_messages.csv · một dòng là một lần lời bạn học AI hiện ra với một người học (16.577)**

| Cột | Nghĩa |
| :---- | :---- |
| agent | Bạn học AI nào nói |
| loi\_ai\_ma | Mã lời nói (bài, module, đoạn). Cùng một lời hiện lại nếu người học xem lại đoạn đó |
| vi\_tri\_trong\_video\_giay | Lời hiện ở giây nào của video |

## **07\_notebook\_entries.csv · một dòng là một ý chính người học viết trong Sổ hiểu bài (104)**

| Cột | Nghĩa |
| :---- | :---- |
| module, y\_chinh | Phần bài và mã ý chính soạn sẵn mà người học viết về |
| che\_do | viet tự viết lại ý · on\_tap trả lời câu ôn |
| hoc\_vien\_viet | **Nguyên văn** bản người học viết (bản cuối cùng) |
| snoop\_nhan\_xet | Nhận xét của Snoop cho bản đó: phần đã đúng, rồi phần nên sửa, cách nhau bằng \` |
| so\_lan\_nho\_nhan\_xet | Người học đã bấm nhờ nhận xét bao nhiêu lần (viết lại rồi nhờ lại thì tăng) |
| tra\_loi\_khi\_on\_tap, snoop\_nhan\_xet\_on\_tap | Câu trả lời khi ôn lại ý đó, và nhận xét của Snoop |

## **08\_notebook\_events.csv · một dòng là một thao tác trong Sổ hiểu bài (764)**

| su\_kien | Ghi khi | Cột có giá trị |
| :---- | :---- | :---- |
| so\_hieu\_bai\_opened | Mở tab sổ | module, so\_y\_cua\_phan, so\_y\_da\_viet |
| so\_hieu\_bai\_reviewed | Snoop nhận xét xong một bản viết | y\_chinh, che\_do, lan\_nho\_nhan\_xet (lần thứ mấy) |
| so\_hieu\_bai\_nghe\_lai | Bấm nghe lại đoạn giảng của một ý | y\_chinh, so\_giay |
| so\_hieu\_bai\_closed | Đóng tab sổ | module, so\_giay (mở bao lâu) |
| so\_hieu\_bai\_on\_tap\_shown, …\_clicked | Thẻ nhắc ôn hiện ra, được bấm | y\_chinh |
| so\_hieu\_bai\_bang\_the\_opened, …\_closed | Mở, đóng Bảng thẻ (sắp các ý thành sơ đồ) | so\_the |

## **hand\_label\_sheet.csv · 30 tin để gắn tay ở Chặng 3**

30 tin chọn sẵn từ 05\_tutor\_chat.csv, đủ các kiểu. \| Cột \| Nghĩa \| \|---\|---\| \| stt, ma\_tin \| Số thứ tự trên phiếu, mã tin (nối với file 05\) \| \| loi\_ai\_dang\_duoc\_tra\_loi \| Với tin trả lời: lời AI mà người học đang trả lời \| \| tin\_truoc\_cua\_nguoi\_hoc\_trong\_hoi\_thoai \| Tin ngay trước của cùng người, cùng video, cách không quá 45 phút (nếu có) \| \| cau\_hoc\_vien\_viet \| Tin cần gắn nhãn \| \| nhan\_nguoi\_1, nhan\_nguoi\_2, nhan\_chot, ghi\_chu \| Ô để cặp điền ngay trên phiếu này. Phiếu có chữ tin nên không nộp; khi nộp, chép mã tin và các cột nhãn sang work/3-labeling/hand-labels.csv \|

## **Giới hạn**

* Bản xuất ngày 30/11, cũ hơn app hiện tại. Bạn có thể thấy trên app vài tính năng chưa có trong data (chuỗi ngày học, ghi chú tự do trong sổ…).  
* Không có chữ người học gõ nháp, không có nhật ký quản trị.  
* Luật che tên tự động đôi khi che nhầm cả chữ thường thành \[TÊN\].

