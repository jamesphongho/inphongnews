---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Token là gì trong AI, vì sao chatbot báo hết lượt?
duong_dan: token-la-gi-trong-ai
tu_khoa: token là gì trong AI
mo_ta: Token là gì trong AI, khác một chữ ra sao, vì sao chatbot báo hết lượt hoặc báo đầy cuộc trò chuyện? Cách phân biệt từng thông báo và cách dùng đỡ tốn.
sapo: Token là gì trong AI? Là mẩu chữ nhỏ mà chatbot đọc và viết. Câu hỏi, tệp đính kèm, câu trả lời đều tốn token, dùng quá mức hãng cho thì bạn thấy báo hết lượt.
ngay_dang: 2027-01-21
dang_luc: 2027-01-21T07:00+07:00
anh_alt: Ảnh bìa bài giải thích token là gì trong AI
---
## Token là gì trong AI?

Nhà có đòn bánh tét. Chẳng ai cầm nguyên đòn mà cắn, phải cắt ra từng khoanh rồi mới gắp. Chatbot cũng không nuốt nguyên câu bạn gõ.

Nó cắt câu thành từng khoanh nhỏ rồi mới xử lý. Mỗi khoanh là một token.

Một token có thể là nguyên một từ, một khúc của từ, một chữ cái hay một dấu câu. Google lấy ví dụ từ tiếng Anh "unwatched" có thể bị cắt làm ba khoanh: "un", "watch", "ed". Khoảng trắng và chữ hoa cũng làm cách cắt thay đổi.

Lúc trả lời thì ngược lại, chatbot viết ra từng token nối nhau. Vì vậy bạn thấy chữ hiện dần trên màn hình.

## Một token bằng bao nhiêu chữ?

Với tiếng Anh, OpenAI cho cách ước lượng: 100 token vào khoảng 75 từ. Từ đó tính ra:

| Đoạn văn tiếng Anh | Ước chừng |
|---|---|
| Tin nhắn 30 từ | 40 token |
| Email 150 từ | 200 token |
| Bài 1.500 từ | 2.000 token |

Đừng đem tỷ lệ này áp thẳng cho tiếng Việt. OpenAI ghi rõ mỗi ngôn ngữ một khác, cùng một đoạn mà đổi mô hình thì số token cũng đổi. Muốn biết chính xác, người làm phần mềm dùng công cụ đếm của từng hãng. Người dùng bình thường chỉ cần nhớ một điều: đoạn càng dài, tốn càng nhiều.

Có một khoản ít ai để ý. Nhiều mô hình "suy nghĩ" trước khi trả lời, và phần nghĩ đó cũng tính token dù bạn không nhìn thấy. Câu trả lời ba dòng có khi tốn hơn vẻ ngoài của nó.

## Vì sao chatbot báo hết lượt?

Có ba loại thông báo hay bị gộp làm một. Cách xử lý của chúng khác nhau.

| Thông báo nói gì | Nghĩa là | Làm gì |
|---|---|---|
| Đã hết lượt, thử lại lúc mấy giờ | Dùng quá mức hãng cho trong một khoảng thời gian | Chờ tới giờ ghi trên màn hình |
| Cuộc trò chuyện đã đầy, "Context window full" | Riêng cuộc này quá dài | Mở cuộc mới, dùng được ngay |
| Hết lượt tạo ảnh, tải tệp | Một công cụ có mức riêng đã cạn | Chờ công cụ đó, phần chat có thể vẫn dùng được |

**Loại thứ nhất** giống suất ăn theo buổi. Với Claude, trang trợ giúp nói mức dùng phụ thuộc độ dài, độ phức tạp của cuộc trò chuyện, tính năng và mô hình bạn chọn. Nên cùng một buổi, có hôm bạn hỏi được nhiều câu, có hôm vài câu đã hết.

**Loại thứ hai** giống cái đĩa chỉ bày được chừng ấy khoanh bánh. Cái đĩa này tên là cửa sổ ngữ cảnh (context window), tức lượng chữ chatbot giữ trước mặt trong một cuộc trò chuyện. Cả câu bạn hỏi lẫn câu nó đáp đều nằm trên đĩa. Với ChatGPT, đầy đĩa thì bạn không phải chờ, cứ mở cuộc mới.

Mỗi hãng đặt mức khác nhau và hay đổi. Tính tới tháng 1/2027, ChatGPT miễn phí không chặn số tin nhắn chữ thường ngày, trừ khi có dấu hiệu lạm dụng, nhưng tạo ảnh và tải tệp có mức riêng.

## Vì sao trò chuyện càng dài càng mau hết?

Chatbot không nhớ theo kiểu người. Mỗi lần bạn gửi câu mới, phần đã nói trước đó được đưa vào lại để nó hiểu mạch chuyện. Câu thứ 30 ngắn ngủn vẫn kéo theo 29 câu trước.

Thử tính với số ví dụ, mỗi lượt hỏi và đáp tốn 500 token:

- Lượt 1: đọc và viết 500 token.
- Lượt 10: có 4.500 token cũ đi cùng, tổng 5.000.
- Lượt 30: có 14.500 token cũ đi cùng, tổng 15.000.

Các hãng có cách tóm tắt hoặc lưu sẵn để đỡ tốn, nên con số thật sẽ thấp hơn. Hướng đi thì vẫn vậy, chuyện càng dài thì mỗi câu càng nặng.

## Dùng sao cho đỡ tốn lượt?

1. **Chuyện mới thì mở cuộc mới.** Hỏi xong công thức Excel, đừng hỏi tiếp thực đơn cuối tuần ở cùng chỗ.
2. **Dán đúng đoạn cần.** Hợp đồng 40 trang mà chỉ vướng điều 7 thì dán điều 7.
3. **Nói rõ ngay từ đầu** muốn dài bao nhiêu, cho ai đọc, trình bày ra sao. Sửa qua sửa lại năm lần tốn hơn viết kỹ một lần.
4. **Gom câu hỏi nhỏ** cùng chủ đề vào một tin nhắn.
5. **Việc dễ thì chọn mô hình nhẹ**, tắt chế độ suy nghĩ lâu nếu ứng dụng cho chọn.

Trước khi bỏ cuộc trò chuyện cũ, bảo chatbot tóm tắt những điều đã chốt trong mười dòng, đọc lại cho đúng rồi dán sang cuộc mới.

## Liên quan gì tới bạn

Học sinh, dân văn phòng ở mình hay dán cả tệp vào rồi hỏi từng câu lẻ. Gần tới hạn nộp thì hết lượt. Việc gấp, hãy để dành lượt cho phần khó, còn sửa chính tả, đổi cỡ chữ thì làm trong Word.

Thấy báo hết, đọc kỹ dòng chữ trước khi bấm nâng cấp. Nếu chỉ là cuộc trò chuyện đầy thì mở cuộc mới là xong, khỏi tốn tiền. Còn ai rao bán "token không giới hạn" qua tin nhắn rồi đòi mật khẩu tài khoản của bạn thì đừng đưa.

## Nguồn

- [OpenAI – Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens): token là gì, tỷ lệ ước lượng cho tiếng Anh, token suy nghĩ.
- [OpenAI – ChatGPT Free Tier FAQ](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq): mức dùng bản miễn phí, nghĩa của thông báo "Context window full".
- [Google – Giới thiệu về các mô hình ngôn ngữ lớn](https://developers.google.com/machine-learning/crash-course/llm?hl=vi): cách cắt từ thành token.
- [Claude – How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work): khác nhau giữa giới hạn lượt dùng và giới hạn độ dài.
- [Claude – Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows): phần trò chuyện trước được cộng dồn qua từng lượt.
