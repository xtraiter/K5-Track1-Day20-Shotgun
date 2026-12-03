# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách dựng: lấy ngẫu nhiên 50 tin sau khi lọc `dev`, `labcoach-k3` (`random_state=20`), đọc hết, ghi các kiểu nhu cầu rồi gộp lại. Ví dụ trong bảng được chọn từ toàn bộ file 05 cho rõ nghĩa, không nhất thiết nằm trong 50 tin đó. Không ví dụ nào thuộc 30 tin của phiếu gắn tay.

**Tỷ lệ `khac`:** 2/300 tin (0,7%) trong mẫu 300 do model gắn theo prompt v2 (`labels.csv`), dưới ngưỡng 10%, nên chưa cần tách thêm nhãn.

**Phạm vi:** bộ B đo **nội dung nhu cầu**, không đo mức chủ động (đó là bộ A). Tin bấm nút vẫn được gắn bộ B theo nội dung câu tự điền. Tin bộ A là `coc_loc` hoặc `ngoai_bai` thì bộ B ghi `khong_ap_dung`.

| Nhãn | Định nghĩa | Ví dụ từ data | Dễ nhầm với | Đội sản phẩm làm gì nếu nhãn này nhiều |
|---|---|---|---|---|
| `hieu_khai_niem` | Hỏi nghĩa, cơ chế hoặc so sánh một khái niệm **trong bài**, lần đầu | T00986 (api là gì), T02159 (RLHF dạy model thế nào) | `giai_thich_lai`: nếu đã hỏi về ý đó và nói "chưa hiểu" thì là giải thích lại | Soạn sẵn giải thích ngắn và ví dụ cho các khái niệm hay bị hỏi |
| `giai_thich_lai` | Đã nghe hoặc đã được trả lời nhưng **chưa hiểu**, xin giải thích lại, đơn giản hơn, hoặc ví dụ khác | T00884 (chưa hiểu few-shot, xin ví dụ), T02030 (giải thích đơn giản hơn, chưa hiểu attention) | `hieu_khai_niem`: không có dấu hiệu "chưa hiểu" hay "lại" thì là hỏi lần đầu | Thêm cách giải thích thứ hai (ví dụ đời thường, hình), đánh dấu đoạn video cần làm lại |
| `kiem_tra_cach_hieu` | Nêu cách hiểu, áp dụng hoặc trả lời câu hỏi của AI để kiểm xem mình hiểu đúng chưa | T01004 (so tra đơn với hoàn phí), T01276 (giải thích vì sao kho dữ liệu trả sai) | `hieu_khai_niem`: câu hỏi kèm ý của mình ("có phải…?") vẫn là kiểm tra cách hiểu nếu ý đó là của người học | Cho AI phản hồi đúng/sai vào chính ý người học, không giảng lại từ đầu |
| `lam_bai` | Liên quan câu hỏi, quiz, mini lab: xin đáp án, hỏi vì sao chọn sai, xin đề ôn | T01537 (vì sao mình chọn sai câu này), T00756 (cả câu hỏi và các đáp án cho tôi) | `kiem_tra_cach_hieu`: nộp ý của mình kèm lý do là kiểm hiểu; chỉ xin đáp án là làm bài | Xem câu hỏi nào hay sai, viết lại phần giải thích sau câu sai |
| `dinh_huong_hoc` | Hỏi bài hôm nay học gì, xin tóm tắt, tìm đoạn trong video, hỏi cách học, lịch lớp | T00172 (tóm tắt hôm nay), T02026 (tìm cho tôi đoạn nói về gpu) | `hieu_khai_niem`: "tìm đoạn nói về X" là định hướng; "X là gì" là hiểu khái niệm | Thêm mục lục, tóm tắt và tìm kiếm trong video |
| `kien_thuc_mo_rong` | Hỏi để học nhưng **ngoài phạm vi bài**: thực tiễn, xu hướng, kiến thức liên quan | T00771 (xu hướng prompt engineering hiện nay), T00576 (kiểm tra auth trong product thực tế) | `hieu_khai_niem`: khái niệm có trong bài thì là hiểu khái niệm, dù AI có từ chối | Quyết định Snoop có nên trả lời ngoài bài không; giảm từ chối nhầm |
| `khong_ap_dung` | Tin bộ A là `coc_loc` hoặc `ngoai_bai`: không có nhu cầu học | — | — | Đo ở bộ A |
| `khac` | Có nội dung học nhưng không thuộc nhãn nào ở trên (mục tiêu < 10%) | — | — | Nếu vượt 10% thì phải tách thêm nhãn |