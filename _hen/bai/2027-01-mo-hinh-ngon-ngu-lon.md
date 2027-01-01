---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Mô hình ngôn ngữ lớn là gì, nó đoán chữ như thế nào?
duong_dan: mo-hinh-ngon-ngu-lon
tu_khoa: mô hình ngôn ngữ lớn là gì
mo_ta: Mô hình ngôn ngữ lớn là gì, vì sao chỉ đoán chữ kế tiếp mà viết được cả bài? Giải thích bằng tục ngữ và câu tiếng Việt, không cần biết lập trình.
sapo: Mô hình ngôn ngữ lớn là gì? Là phần mềm đã đọc một lượng văn bản khổng lồ để tính xem chữ nào hợp lý nhất đứng kế tiếp. Nó viết từng mẩu chữ một, nối dần thành câu, thành bài.
ngay_dang: 2027-01-25
dang_luc: 2027-01-25T19:00+07:00
anh_alt: Ảnh bìa bài giải thích mô hình ngôn ngữ lớn là gì
---
## Mô hình ngôn ngữ lớn là gì?

Chơi trò đố tục ngữ với bà ngoại. Bạn đọc "Ăn quả nhớ kẻ trồng", bà nói ngay "cây". Bà không mở sách ra tra. Bà nghe câu ấy cả đời, chữ sau tự bật ra.

Mô hình ngôn ngữ lớn, tiếng Anh là large language model, viết tắt **LLM**, chơi đúng trò đó ở quy mô khổng lồ. Nó được cho "đọc" sách, trang web, bài viết, mã lập trình, tới hàng tỷ hoặc hàng nghìn tỷ từ. Từ đó nó học ra chữ nào hay đi với chữ nào, trong hoàn cảnh nào. ChatGPT, Gemini, Claude, Copilot đều chạy trên loại mô hình này.

## Nó đoán chữ như thế nào?

Thử với câu: "Sáng nay trời mưa to, tôi mặc áo ___ đi làm".

Mô hình chấm khả năng cho rất nhiều chữ có thể điền vào. Số trong bảng do In-Phong đặt ra để minh họa:

| Chữ kế tiếp | Khả năng |
|---|---|
| mưa | 86% |
| khoác | 7% |
| ấm | 3% |
| dài | 1% |
| những chữ khác | 3% |

Nó chọn "mưa", gắn vào câu, rồi nhìn lại cả câu mới để đoán chữ tiếp theo. Cứ lặp như vậy tới khi xong. Một bài 500 chữ là hàng trăm lần đoán nối nhau.

Bỏ cụm "trời mưa to" đi, bảng trên đổi ngay. "Mưa" tụt xuống, "ấm" hay "dài" có thể lên đầu. Mô hình đoán dựa vào mọi thứ đứng trước, nên bạn kể càng rõ hoàn cảnh, nó đoán càng trúng ý.

Thực ra đơn vị nó đoán là token, có khi nhỏ hơn một chữ. Ở đây coi mỗi token là một chữ cho dễ hình dung.

## Đoán chữ thôi sao viết được cả bài, giải được toán?

Muốn đoán đúng, mô hình phải nắm được nhiều thứ nằm sau con chữ. Xem hai câu này:

- Con mèo không nhảy lên tủ vì **nó** quá mệt.
- Con mèo không nhảy lên tủ vì **nó** quá cao.

Câu đầu, "nó" là con mèo. Câu sau, "nó" là cái tủ. Bạn hiểu ngay nhờ chữ cuối.

Mô hình có một cơ chế gọi là tự chú ý (self-attention), cho từng chữ nhìn quanh xem chữ nào trong câu liên quan tới mình nhiều nhất. Nhờ vậy nó nối được "nó" với đúng vật.

Kiến trúc dùng cơ chế này tên là **Transformer**. Xếp nhiều lớp chồng lên nhau, lớp đầu thường lo ngữ pháp, lớp sau nắm những thứ tinh tế hơn như tình cảm, ngữ cảnh, chủ đề.

## "Lớn" là lớn cái gì?

Lớn ở hai chỗ: lượng chữ đã đọc và số **tham số**.

Hãy nghĩ tham số như những núm vặn nhỏ bên trong mô hình. Lúc mới tạo, núm nào cũng vặn bừa, đoán sai be bét. Người ta che một chữ, bắt nó đoán, sai thì chỉnh các núm một chút.

Làm đi làm lại với hàng triệu ví dụ, các núm dần vào chỗ. Mô hình lớn có hàng trăm tỷ núm như vậy, có loại tới hàng nghìn tỷ.

Chữ nó đọc không được cất thành kho để lục lại. Thứ còn lại sau khi học là vị trí của các núm. Giống như bà ngoại thuộc tục ngữ mà không giữ quyển sách nào trong đầu.

Xong bước này, mô hình mới chỉ giỏi viết tiếp. Hãng còn phải dạy thêm bằng ví dụ hỏi đáp và lời chấm của người, để nó biết trả lời, biết từ chối, biết giữ giọng lịch sự.

## Vì sao hỏi hai lần ra hai câu khác nhau?

Mô hình không luôn lấy chữ đứng đầu bảng. Google giải thích rằng phần mềm có thể chọn chữ có khả năng cao nhất, hoặc bốc ngẫu nhiên trong nhóm chữ có khả năng đủ cao. Cho bốc một chút thì văn đỡ cứng.

Chỉ cần chữ thứ ba khác đi, các chữ sau sẽ rẽ sang hướng khác. Muốn viết quảng cáo, chuyện đó có lợi, bấm lại vài lần để chọn. Muốn tính tiền lương thì không, hãy dùng bảng tính.

## Cái nó làm tốt, cái nó làm kém

| Làm tốt | Hay vướng |
|---|---|
| Viết lại, rút gọn, đổi giọng văn | Đếm chữ, cộng trừ số dài khi không có công cụ tính |
| Dịch, giải thích từ khó | Chuyện xảy ra sau đợt huấn luyện |
| Nghĩ ra nhiều ý để chọn | Chuyện riêng của bạn mà bạn chưa kể |
| Tóm tắt văn bản bạn đưa vào | Nhớ lại chính xác từng con số đã đọc lúc học |

Nhìn bảng sẽ thấy một quy luật. Đưa sẵn tài liệu cho nó xử lý thì đáng tin hơn bắt nó lục trí nhớ. Nhiều chatbot giờ gắn thêm tìm web và máy tính tay để bù cho cột bên phải.

## Liên quan gì tới bạn

Bàn phím điện thoại gợi ý ba chữ trên đầu là người họ hàng nhỏ của LLM. Bạn thử gõ "Chúc mừng năm" rồi cứ bấm chữ gợi ý ở giữa mười lần. Câu ra trôi được vài chữ rồi lan man, vì nó nhìn được rất ít chữ phía trước. LLM nhìn được cả cuộc trò chuyện.

Biết nó đoán theo hoàn cảnh, bạn sẽ đổi cách hỏi. Thay cho "viết đơn xin nghỉ", hãy gõ: "Tôi là công nhân may, xin nghỉ 2 ngày vì con ốm, gửi chuyền trưởng, viết ngắn và lễ phép". Mỗi chi tiết thêm vào là một lần thu hẹp bảng khả năng, câu ra sẽ giống chuyện của bạn hơn là chuyện của ai đó.

## Nguồn

- [Google – Giới thiệu về các mô hình ngôn ngữ lớn](https://developers.google.com/machine-learning/crash-course/llm?hl=vi): bảng khả năng, cách chọn chữ cao nhất hoặc ngẫu nhiên.
- [Google – Mô hình ngôn ngữ lớn là gì?](https://developers.google.com/machine-learning/crash-course/llm/transformers?hl=vi): Transformer, tự chú ý, tham số, cách che chữ để huấn luyện.
- [IBM – What are large language models?](https://www.ibm.com/think/topics/large-language-models): quy mô dữ liệu, vòng lặp đoán từng token, bước dạy thêm bằng lời chấm của người.
- [Claude – Glossary](https://platform.claude.com/docs/en/about-claude/glossary): giai đoạn học đoán chữ và giai đoạn tinh chỉnh.
