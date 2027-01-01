---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Mô hình AI mã nguồn mở chạy được trên laptop RAM 16 GB
duong_dan: mo-hinh-ai-ma-nguon-mo
tu_khoa: mô hình AI mã nguồn mở
mo_ta: So 8 mô hình AI mã nguồn mở và trọng số mở cho laptop RAM 16 GB: file nặng mấy GB, được dùng bán hàng không, hãng có ghi tiếng Việt không.
sapo: Mô hình AI mã nguồn mở nên thử trước trên laptop RAM 16 GB là Qwen3.5 9B và Gemma 4 12B, file từ 6,6 tới 8 GB. Muốn hãng ghi đích danh tiếng Việt thì xem LFM3-1.7B, giấy phép có điều kiện. Riêng gpt-oss-20b quá chật.
ngay_dang: 2027-02-05
dang_luc: 2027-02-05T12:00+07:00
anh_alt: Ảnh bìa bài so mô hình AI mã nguồn mở cho laptop RAM 16 GB
---
## Mô hình AI mã nguồn mở cho RAM 16 GB: bảng so 8 món

Tất cả số GB đều là bản nén cỡ 4 bit, loại hay dùng cho máy cá nhân. Cột "còn dư" là bài tự tính, lấy 16 trừ dung lượng file, chưa trừ phần Windows và trình duyệt đang chiếm, nên số thật luôn thấp hơn. Hai dòng cuối có giấy phép riêng, không phải mã nguồn mở đúng nghĩa.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | File bản nén 4 bit | Còn dư trên 16 GB (ước tính) | Giấy phép mô hình, dùng bán hàng | Vướng ở đâu | Tiếng Việt |
|---|---|---|---|---|---|
| [Qwen3.5 9B](https://huggingface.co/Qwen/Qwen3.5-9B) | 6,6 GB | 9,4 GB | Apache 2.0, được | Mặc định nghĩ dài rồi mới đáp | 201 thứ tiếng, không nêu tên |
| [Gemma 4 12B](https://huggingface.co/google/gemma-4-12B-it) | 8,0 GB | 8 GB | Apache 2.0, được | Mở thêm nhiều ứng dụng là chật | Học hơn 140 thứ tiếng, không nêu tên |
| [Ministral 3 8B](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | 6,0 GB | 10 GB | Apache 2.0, được | Bản từ tháng 12/2025 | Không nằm trong các tiếng nêu tên |
| [Granite 4.2 8B](https://huggingface.co/ibm-granite/granite-4.2-8b) | 5,3 GB | 10,7 GB | Apache 2.0, được | Tinh chỉnh chủ yếu bằng tiếng Anh | Không nằm trong 12 tiếng đã thử |
| [Phi-4-mini](https://huggingface.co/microsoft/Phi-4-mini-instruct) | 2,5 GB | 13,5 GB | MIT, được | Nhớ ít kiến thức, dữ liệu tới 6/2024 | Không có trong danh sách |
| [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | 14 GB | 2 GB | Apache 2.0, được | File gần kín RAM, Windows không đủ chỗ | Thẻ mô hình không ghi ngôn ngữ |
| [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B) | 1,1 GB | 14,9 GB | LFM 1.0, doanh thu dưới 10 triệu USD/năm | Nhỏ, hãng dặn kèm tra cứu | Có nêu tên |
| [Tiny Aya Global](https://huggingface.co/CohereLabs/tiny-aya-global) | 2,1 GB | 13,9 GB | CC BY-NC 4.0, không được | Phải đăng nhập, đồng ý điều khoản | Có nêu tên |

## Xếp theo tiêu chí nào

Bảng chia bốn nhóm. Hai dòng đầu có giấy phép mở, vừa máy, hãng nói mô hình học hơn trăm thứ tiếng. Ba dòng kế cũng mở và vừa máy, nhưng tiếng Việt không được nêu tên, xếp từ file lớn xuống nhỏ. Dòng thứ sáu mở thật nhưng chật RAM. Hai dòng cuối ghi rõ tiếng Việt, đổi lại giấy phép có điều kiện, nên không tính là mã nguồn mở theo nghĩa chặt.

Thông tin xem ngày 01/01/2027. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món. Chưa thấy hãng nào trong bảng công bố điểm tiếng Việt đo trên laptop, nên bảng không chấm món nào viết tiếng Việt hay hơn.

## Vì sao 16 GB chỉ nên tải file cỡ 8 GB

Lúc chạy, cả file mô hình phải nằm trong bộ nhớ. Google nói rõ bảng dung lượng của họ chỉ tính phần mô hình, chưa tính phần mềm và đoạn chat. Chat càng dài, dán tài liệu càng dày thì phần cộng thêm càng lớn.

Bài này gợi ý một mốc dễ nhớ: file không quá nửa RAM, tức khoảng 8 GB. Mốc đó là ước tính, chưa chạy thử. Trang llama.app, do nhóm làm llama.cpp lập, cũng chia gần như vậy: LFM3 và Ministral 3 cho máy từ 8 GB, Gemma 4 từ 16 GB, còn GPT-OSS từ 24 GB. Mức này ghi chung cho cả dòng, không tách từng cỡ.

Muốn biết máy mình dư bao nhiêu, mở những ứng dụng bạn vẫn dùng hằng ngày, bấm Ctrl + Shift + Esc, vào Hiệu suất (Performance), chọn Bộ nhớ (Memory), xem số Khả dụng (Available). Bài gợi ý số đó lớn hơn file mô hình ít nhất 2 GB. Thiếu thì lấy bản nhỏ hơn.

## Từng mô hình: được gì, kẹt gì

### Qwen3.5

**Hợp với:** việc chung, máy còn dư khoảng 9 GB.

Alibaba phát hành nhiều cỡ. Bản 9B là cỡ lớn vừa phải cho 16 GB, bản 4B chỉ 3,3 GB cho ngày máy mở nhiều thứ. Cả hai nhận được ảnh. Nó có thói quen viết ra phần suy nghĩ trước khi trả lời, máy không có card rời sẽ phải đợi lâu hơn; phần mềm nào có nút tắt Thinking thì tắt khi hỏi chuyện đơn giản. Trên Ollama nên chọn đúng nhãn `q4_K_M`, vì có bản khác cùng cỡ 9B nặng tới 9 GB.

### Gemma 4

**Hợp với:** đọc ảnh, tóm tắt, máy ít mở ứng dụng.

Đời này Google chuyển sang Apache 2.0, dễ dùng cho việc kinh doanh. Google ghi bản 12B cần 6,7 GB ở mức 4 bit, còn file trên Ollama là 8,0 GB, nên bảng lấy số lớn hơn. Có bản nén riêng của Google nhãn `qat` nặng 7,2 GB. Vẫn chật thì lùi về E4B 6,6 GB hoặc E2B 4,6 GB. Thẻ mô hình nói dùng tốt ngay với hơn 35 thứ tiếng trong số hơn 140 tiếng đã học, và không liệt kê đó là những tiếng nào.

### Ministral 3 8B

**Hợp với:** chat và đọc ảnh bằng tiếng Anh, Pháp.

File 6,0 GB đã gồm phần nhìn ảnh. Mistral AI viết là hỗ trợ hàng chục thứ tiếng rồi kể tên 11, trong đó có Trung, Nhật, Hàn, không có Việt. Điều này chưa nói nó không hiểu tiếng Việt, chỉ là hãng không hứa. Nhà này còn bản 3B nặng 3,0 GB và bản 14B nặng 9,1 GB. Với 16 GB thì bản 14B đã vượt mốc nửa RAM. Ai chỉ soạn bài bằng tiếng Việt nên thử hai dòng đầu bảng trước.

### Granite 4.2

**Hợp với:** công ty cần giấy phép rõ ràng.

IBM ra bản này ngày 25/08/2026, nhắm vào doanh nghiệp: suy luận, viết code, gọi công cụ. Thẻ mô hình liệt kê 12 thứ tiếng đã thử và nói tiếng khác có thể chạy được nhưng chưa thử đủ. Granite chỉ đọc chữ, không xem ảnh. Ngoài bản 8B còn bản 3B, 2,2 GB. Phần suy nghĩ bật sẵn, có chế độ tắt hoặc nghĩ ít. Nhờ nó viết mô tả sản phẩm tiếng Việt thì nên đọc lại kỹ từng câu.

### Phi-4-mini

**Hợp với:** máy yếu, việc toán và suy luận ngắn.

Microsoft cho ra từ tháng 2/2025, lâu nhất bảng. Hãng viết thẳng là mô hình quá nhỏ để chứa nhiều kiến thức, có thể trả lời sai sự thật. Danh sách 23 thứ tiếng có Thái mà không có Việt, kèm câu báo trước rằng tiếng ngoài tiếng Anh sẽ kém hơn. Hỏi tin mới, giá cả, luật lệ thì đừng trông vào nó. Lợi thế là file nhỏ, máy vẫn rảnh bộ nhớ cho việc khác.

### gpt-oss-20b

**Hợp với:** máy từ 24 GB bộ nhớ trở lên.

OpenAI ghi mô hình chạy trong 16 GB bộ nhớ. Đó là bộ nhớ dành cho mô hình, còn laptop 16 GB phải nuôi thêm Windows. File 14 GB nạp vào là còn khoảng 2 GB cho mọi thứ khác, máy dễ phải mượn ổ cứng làm RAM và ì hẳn. Nó có mặt ở đây để bạn khỏi tải nhầm vì thấy chữ "16GB". Thấy máy khựng thì đóng phần mềm, xóa mô hình, chọn món ở hai dòng đầu.

### LFM3-1.7B

**Hợp với:** cần tiếng Việt, máy rất ít RAM trống.

Liquid AI ghi tên tiếng Việt trong 16 thứ tiếng hỗ trợ, và nói bản 4 bit cần khoảng 1 GB bộ nhớ. Hãng khuyên kèm công cụ tra cứu khi hỏi kiến thức, không khuyên dùng cho suy luận nhiều bước. Trên Windows, hãng chỉ đường mở bằng app Llama hoặc LM Studio; lệnh Ollama họ ghi cho máy Mac. Giấy phép LFM cho kinh doanh khi doanh thu năm dưới 10 triệu USD, nên tiệm nhỏ nằm dưới mức này, công ty lớn phải hỏi hãng.

### Tiny Aya Global

**Hợp với:** học tập, nghiên cứu, dịch thử cho vui.

Cohere Labs làm mô hình này riêng cho nhiều thứ tiếng, hơn 70, có tiếng Việt, cỡ 3,35 tỷ tham số. Giấy phép chỉ cho dùng phi thương mại. Viết caption bán hàng, trả lời khách, chạy trong công ty đều nằm ngoài phạm vi đó, muốn dùng phải liên hệ hãng. Trang chính còn đòi đăng nhập và chia sẻ thông tin liên hệ. Mỗi lần nó chỉ đọc được khoảng 8.000 token, dán tài liệu dài vào là tràn.

## Mã nguồn mở hay trọng số mở

Nhiều hãng gọi sản phẩm của mình là "open weights", trọng số mở. Trọng số là file mô hình đã học xong, bạn tải về chạy được, sửa tiếp được. Dữ liệu dùng để dạy thì thường không kèm. Người dùng bình thường cần để ý dòng License hơn là tên gọi: Apache 2.0 và MIT cho dùng kinh doanh, chữ NC nghĩa là phi thương mại.

Phần mềm mở file mô hình lại có giấy phép khác nữa. Chọn phần mềm thì xem bài [chạy AI local trên máy tính](/cong-nghe-ai/chay-ai-local/); bài đó so chương trình, bài này so thứ nạp vào chương trình.

## Chọn nhanh theo nhu cầu

- Mới thử lần đầu, máy 16 GB: Qwen3.5 9B, chậm quá thì xuống 4B.
- Cần đọc ảnh chụp, ảnh tài liệu: Gemma 4 12B hoặc Qwen3.5.
- Muốn hãng ghi rõ tiếng Việt và dùng cho shop nhỏ: LFM3-1.7B.
- Công ty cần giấy phép đơn giản, việc tiếng Anh: Granite 4.2 8B.
- Máy đang mở cả chục tab: Phi-4-mini hoặc Qwen3.5 4B.
- Chỉ học và nghịch thử: Tiny Aya Global.

## Liên quan gì tới bạn

Nhiều laptop văn phòng ở Việt Nam có 16 GB RAM và dùng card tích hợp. Card loại này mượn chung RAM của máy, nên đừng cộng thêm bộ nhớ card vào số 16.

Trước khi giao việc thật, cho hai mô hình cùng làm ba bài: viết lại một tin nhắn khách có dấu đầy đủ, tóm tắt một trang hợp đồng mẫu, tính tiền một đơn có giảm giá. Chấm theo lỗi dấu, số sai và chỗ tự thêm. Mô hình nào sai ít hơn thì giữ, xóa cái kia cho nhẹ ổ.

Shop dùng AI để viết bài bán hàng thì lưu lại tên mô hình và ảnh chụp dòng License ngày tải. Đời sau hãng có thể đổi giấy phép, giữ lại để có cái đối chiếu.

Chạy lâu máy sẽ nóng và quạt hú. Cắm sạc, kê máy chỗ thoáng, đừng để trên nệm.

## Nguồn

- [Qwen3.5 9B – Thẻ mô hình](https://huggingface.co/Qwen/Qwen3.5-9B): Apache 2.0, 201 ngôn ngữ, nghĩ trước khi đáp (xem ngày 01/01/2027).
- [Ollama – Qwen3.5](https://ollama.com/library/qwen3.5/tags): dung lượng 9B, 4B (xem ngày 01/01/2027).
- [Gemma 4 12B – Thẻ mô hình](https://huggingface.co/google/gemma-4-12B-it): giấy phép, số ngôn ngữ (xem ngày 01/01/2027).
- [Google – Gemma 4 overview](https://gemma.ai/models/gemma-4/): bộ nhớ 4 bit 6,7 GB, chưa tính phần mềm và đoạn chat (xem ngày 01/01/2027).
- [Ollama – Gemma 4](https://ollama.com/library/gemma4/tags): dung lượng 12B, E4B, E2B, bản qat (xem ngày 01/01/2027).
- [Ministral 3 8B – Thẻ mô hình](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512): Apache 2.0, danh sách tiếng (xem ngày 01/01/2027).
- [Ollama – Ministral 3](https://ollama.com/library/ministral-3): dung lượng 3B, 8B, 14B (xem ngày 01/01/2027).
- [Granite 4.2 8B – Thẻ mô hình](https://huggingface.co/ibm-granite/granite-4.2-8b): ngày ra, 12 ngôn ngữ, Apache 2.0 (xem ngày 01/01/2027).
- [Ollama – Granite 4.2](https://ollama.com/library/granite4.2): dung lượng 3B, 8B (xem ngày 01/01/2027).
- [Phi-4-mini – Thẻ mô hình](https://huggingface.co/microsoft/Phi-4-mini-instruct): MIT, 23 ngôn ngữ, hạn dữ liệu, hạn chế (xem ngày 01/01/2027).
- [Ollama – Phi-4-mini](https://ollama.com/library/phi4-mini): dung lượng 2,5 GB (xem ngày 01/01/2027).
- [gpt-oss-20b – Thẻ mô hình](https://huggingface.co/openai/gpt-oss-20b): Apache 2.0, câu chạy trong 16 GB (xem ngày 01/01/2027).
- [Ollama – gpt-oss](https://ollama.com/library/gpt-oss): dung lượng 14 GB (xem ngày 01/01/2027).
- [LFM3-1.7B – Thẻ mô hình](https://huggingface.co/LiquidAI/LFM3-1.7B) và [giấy phép](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE): tiếng Việt, mức 10 triệu USD (xem ngày 01/01/2027).
- [LFM3-1.7B – Bản GGUF](https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF): dung lượng, phần mềm mở được trên Windows (xem ngày 01/01/2027).
- [Tiny Aya Global – Thẻ mô hình](https://huggingface.co/CohereLabs/tiny-aya-global): CC BY-NC, tiếng Việt, 8K, đòi đăng nhập (xem ngày 01/01/2027).
- [Tiny Aya Global – Bản GGUF](https://huggingface.co/CohereLabs/tiny-aya-global-GGUF): dung lượng bản nén (xem ngày 01/01/2027).
- [llama.app – Models](https://llama.app/models): mức bộ nhớ gợi ý cho từng mô hình (xem ngày 01/01/2027).
