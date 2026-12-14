---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: AI tạo ảnh hoạt động thế nào, từ chữ thành hình ra sao?
duong_dan: ai-tao-anh-hoat-dong
tu_khoa: AI tạo ảnh hoạt động thế nào
mo_ta: AI tạo ảnh hoạt động thế nào? Giải thích dễ hiểu mô hình khuếch tán: từ một đám nhiễu, AI gọt dần thành bức ảnh theo câu mô tả, và vì sao hay vẽ sai tay.
sapo: AI tạo ảnh hoạt động thế nào? Phần lớn công cụ bắt đầu từ một đám nhiễu lấm tấm, rồi gỡ nhiễu từng chút theo câu mô tả của bạn, cho tới khi ra một bức ảnh rõ nét.
ngay_dang: 2026-12-17
dang_luc: 2026-12-17T07:00+07:00
anh_alt: Ảnh bìa bài giải thích AI tạo ảnh hoạt động thế nào từ nhiễu thành hình
---
## AI tạo ảnh hoạt động thế nào, nói ngắn gọn?

Nó học cách **gỡ nhiễu**. Cách làm này gọi là mô hình khuếch tán (diffusion), đứng sau nhiều công cụ quen thuộc như Stable Diffusion, DALL-E, Midjourney, Imagen.

Hãy nhớ lại tivi đời cũ mất sóng, màn hình toàn hạt lấm tấm. Giờ tưởng tượng có người thợ chỉnh từng chút, hạt nhiễu bớt dần, và hiện ra một bức tranh. AI tạo ảnh làm đúng việc đó, chỉ là bức tranh hiện ra theo đúng câu bạn mô tả.

## AI học vẽ bằng cách nào?

Bằng cách học làm hỏng ảnh rồi học sửa lại. Theo bài giải thích của IBM, quá trình huấn luyện có hai chiều.

1. **Chiều làm nhiễu:** lấy một bức ảnh thật, rắc thêm nhiễu từng bước nhỏ, cho tới khi chỉ còn một đám hạt vô nghĩa. Bước này không cần học gì, chỉ là làm theo công thức.
2. **Chiều gỡ nhiễu:** cho AI xem ảnh đang bị nhiễu ở một mức nào đó, bắt nó đoán xem phần nhiễu là gì. Đoán sai thì chỉnh, cứ thế lặp lại rất nhiều lần.

Mẹo nằm ở chỗ chia nhỏ. Biến một đám nhiễu thành bức ảnh đẹp chỉ trong một bước thì cực khó. Nhưng gỡ bớt một chút nhiễu khỏi một ảnh hơi nhiễu thì dễ hơn nhiều.

## Câu mô tả của mình biến thành hình bằng cách nào?

Câu chữ được đổi thành một dạng con số mà AI hiểu, rồi dùng để "lái" từng bước gỡ nhiễu. IBM nêu ví dụ một công cụ tên CLIP làm nhiệm vụ đổi chữ thành dạng số như vậy.

Khi bạn gõ "con mèo vàng ngồi trên ghế tre", mỗi bước gỡ nhiễu được đẩy về phía bức ảnh hợp với câu đó. Hãy hình dung người thợ điêu khắc vừa gọt vừa nghe bạn tả, gọt tới đâu sửa hướng tới đó.

Đó cũng là lý do mỗi lần bấm lại ra một ảnh khác. Điểm bắt đầu là một đám nhiễu ngẫu nhiên mới, nên dù cùng câu mô tả, kết quả vẫn khác nhau.

## Cách làm này có từ bao giờ?

Ý tưởng có từ năm 2015, nhưng bùng lên từ năm 2020. Theo IBM, các mốc chính là:

- **2015:** ý tưởng mô hình khuếch tán được đưa ra, lấy cảm hứng từ vật lý.
- **2020:** bài nghiên cứu của Jonathan Ho và cộng sự cho thấy cách này tạo ảnh chất lượng cao.
- **2021–2022:** nhóm của Robin Rombach chuyển việc gỡ nhiễu sang một "bản nén" của bức ảnh thay vì từng điểm ảnh, giúp tốn ít sức máy hơn. Từ đây ra đời Stable Diffusion.

Cách "bản nén" giống như phác thảo trên giấy nháp nhỏ trước rồi mới phóng to. Làm việc trên bản nhỏ nhanh hơn hẳn, đến cuối mới vẽ ra kích thước thật.

## Vì sao AI tạo ảnh hay vẽ sai tay?

Cách giải thích dễ hiểu: AI học hình dáng thường gặp chứ không hiểu bàn tay có năm ngón. Nó chỉ biết các mảng màu nào hay đứng cạnh nhau. Bàn tay lại có nhiều tư thế, ngón che ngón, nên dễ bị ghép sai.

Chính vì vậy, Cục Điều tra Liên bang Mỹ (FBI) khuyên khi nghi một bức ảnh do AI làm, hãy soi bàn tay, bàn chân méo, răng và mắt bất thường, bóng đổ sai hướng. Các công cụ đang giỏi lên rất nhanh, nên những lỗi này ngày càng ít, đừng chỉ dựa vào chúng.

## Liên quan gì tới bạn

- **Muốn ảnh đúng ý:** tả rõ chủ thể, bối cảnh, ánh sáng, góc chụp. Câu càng cụ thể, AI càng ít phải đoán.
- **Ra ảnh chưa ưng:** bấm tạo lại hoặc sửa từng chi tiết trong câu, đừng viết lại từ đầu.
- **Dùng ảnh AI đăng lên mạng:** ghi rõ "ảnh minh họa do AI tạo" để người xem không nhầm là ảnh thật.
- **Gặp ảnh "quá đẹp, quá sốc":** soi bàn tay, chữ, bóng đổ trước khi chia sẻ.
- **Không dùng AI để ghép mặt người thật** vào ảnh khi họ chưa đồng ý.

## Nguồn

- [IBM – What are diffusion models?](https://www.ibm.com/think/topics/diffusion-models): làm nhiễu và gỡ nhiễu, CLIP đổi chữ thành số, các công cụ dùng mô hình khuếch tán, các mốc 2015–2022.
- [Ho, Jain, Abbeel – Denoising Diffusion Probabilistic Models, arXiv 2006.11239, 2020](https://arxiv.org/abs/2006.11239): bài nghiên cứu năm 2020 về tạo ảnh bằng gỡ nhiễu.
- [Rombach và cộng sự – High-Resolution Image Synthesis with Latent Diffusion Models, arXiv 2112.10752](https://arxiv.org/abs/2112.10752): gỡ nhiễu trên bản nén, nhận câu chữ làm điều kiện, giảm sức máy.
- [FBI IC3, cảnh báo I-120324-PSA ngày 3/12/2024](https://www.ic3.gov/PSA/2024/PSA241203): lỗi thường gặp ở ảnh do AI tạo.
