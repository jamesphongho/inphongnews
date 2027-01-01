---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: OCR tiếng Việt mã nguồn mở: 7 công cụ và giấy phép
duong_dan: ocr-tieng-viet
tu_khoa: OCR tiếng Việt
mo_ta: So 7 công cụ OCR tiếng Việt mã nguồn mở: giấy phép phần mềm, giấy phép mô hình, món nào được dùng trong kinh doanh và cài trên Windows cần gì.
sapo: Cần OCR tiếng Việt chạy ngay trên máy và được dùng trong kinh doanh thì xem Tesseract trước, có PDF scan thì thêm OCRmyPDF. Surya giới hạn theo doanh thu. Vintern-1B đã đổi giấy phép, giờ cấm thương mại.
ngay_dang: 2027-02-09
dang_luc: 2027-02-09T12:00+07:00
anh_alt: Ảnh bìa bài so công cụ OCR tiếng Việt mã nguồn mở và giấy phép của từng món
---
## OCR tiếng Việt mã nguồn mở: bảng so giấy phép và chỗ vướng

OCR là đọc chữ trong ảnh rồi chép ra thành chữ sửa được. Ở bảng này, cột đáng nhìn trước là cột "Giấy phép mô hình": phần mềm cho dùng thoải mái mà mô hình cấm thì bạn vẫn không được đem đi kinh doanh.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Dùng kinh doanh được không | Giấy phép phần mềm | Giấy phép mô hình | Vướng ở đâu | Tiếng Việt |
|---|---|---|---|---|---|
| [Tesseract](https://github.com/tesseract-ocr/tesseract) | Được | Apache-2.0 | Apache-2.0 | Không có cửa sổ bấm chuột | Có, tải thêm gói vie |
| [OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) | Được | MPL-2.0 | Dùng bộ chữ của Tesseract | Phải cài Tesseract trước | Theo gói vie của Tesseract |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Được | Apache-2.0 | Apache-2.0 | Cài thêm bộ chạy mô hình | Có trong PP-OCRv6 |
| [EasyOCR](https://www.jaided.ai/easyocr/) | Được theo giấy phép phần mềm | Apache-2.0 | Hãng không ghi riêng | Chưa hỗ trợ chữ viết tay | Có trong danh sách |
| [VietOCR của pbcquoc](https://github.com/pbcquoc/vietocr) | Được theo giấy phép phần mềm | Apache-2.0 | Tác giả không ghi riêng | Ảnh phải cắt theo dòng chữ | Chuyên tiếng Việt, cả chữ viết tay |
| [Surya](https://github.com/datalab-to/surya) | Có điều kiện | Apache-2.0 | OpenRAIL-M sửa đổi | Chặn công ty trên 5 triệu USD | Có, hãng tự đo đạt 63,6% |
| [Vintern-1B v3.5](https://huggingface.co/5CD-AI/Vintern-1B-v3_5) | Không | Không có phần mềm riêng | CC BY-NC 4.0 | Cấm thương mại từ tháng 11/2026 | Chuyên tiếng Việt |

## Xếp theo tiêu chí nào

Bảng xếp theo giấy phép, từ thoáng tới chặt. Bốn nhóm như sau:

- Tesseract, OCRmyPDF, PaddleOCR: phần mềm và mô hình đều ghi giấy phép rõ, dùng kinh doanh được.
- EasyOCR, VietOCR: phần mềm Apache-2.0, còn mô hình tải kèm thì chưa thấy ghi riêng.
- Surya: được hay không tùy doanh thu, vốn gọi và việc bạn làm.
- Vintern-1B: cấm thương mại.

Trong nhóm đầu, món không phải viết code đứng trước, và OCRmyPDF đứng sau Tesseract vì phải nhờ tới nó. Trong nhóm hai, món có bản phát hành mới hơn đứng trước. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món. Số bản và giấy phép xem ngày 01/01/2027.

Tỷ lệ đọc đúng thì không đem so chéo được. Hãng nào có đo cũng đo trên bộ ảnh của mình.

## Bản mới nhất và máy cần gì

| Tên | Bản mới nhất | Máy cần gì | Chạy không cần card rời |
|---|---|---|---|
| [Tesseract](https://github.com/tesseract-ocr/tesseract/releases) | 5.5.6, ngày 19/12/2026 | Có bộ cài Windows 64 bit | Được |
| [OCRmyPDF](https://pypi.org/project/ocrmypdf/) | 17.16.1, ngày 30/12/2026 | Windows, macOS, Linux | Được |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR/releases) | 3.8.0, ngày 03/12/2026 | Python 3.9 trở lên | Được |
| [EasyOCR](https://github.com/JaidedAI/EasyOCR/releases) | 1.7.2, ngày 24/09/2024 | Windows phải cài PyTorch trước | Được, chỉnh một dòng |
| [VietOCR của pbcquoc](https://github.com/pbcquoc/vietocr/releases) | Ngày 13/10/2021, mã sửa 25/11/2026 | Python | Được, mặc định gọi card NVIDIA |
| [Surya](https://github.com/datalab-to/surya/releases) | 0.24.1, ngày 04/12/2026 | Docker hoặc llama-server | Được, qua llama-server |
| [Vintern-1B v3.5](https://huggingface.co/5CD-AI/Vintern-1B-v3_5) | Thẻ sửa ngày 19/12/2026 | Thẻ ghi chạy trên Colab T4 | Thẻ dẫn bản chạy CPU của người khác |

## Từng công cụ: đọc được gì, vướng gì

### Tesseract

**Hợp với:** người cần chép chữ in từ ảnh rõ.

Gọn. Gõ một lệnh, ảnh vào, chữ ra file text hoặc PDF. Muốn đọc tiếng Việt thì tải gói tên `vie` rồi chép vào thư mục tessdata, vì các gói ngoài tiếng Anh phải thêm.

Cần cửa sổ bấm chuột thì dự án có trang liệt kê phần mềm do người khác làm, trong đó có một món cũng tên VietOCR.

Tài liệu của dự án nói ảnh xấu thì nên làm rõ trước khi đưa vào. Chính sách riêng tư cam kết chương trình không gửi dữ liệu ra ngoài nếu bạn không yêu cầu. Bản 5.5.6 vá nhiều lỗi an toàn nên ai đang dùng bản cũ nên lên đời. Bộ cài Windows chưa ký số, dự án báo trước là máy có thể hiện cảnh báo.

### OCRmyPDF

**Hợp với:** kho giấy tờ scan cần tìm theo chữ.

Món này nhận PDF scan rồi xuất ra một file PDF mới, hình giữ nguyên độ nét, thêm một lớp chữ nằm bên dưới. Mở ra là bấm Ctrl+F tìm tên khách, bôi đen chép được. Phần nhận chữ do Tesseract lo, nên tiếng Việt tốt tới đâu là do gói `vie`.

Cài trên Windows hơi cực: Tesseract 64 bit, uv, hãng khuyên thêm Ghostscript, vài bước đòi quyền quản trị. Chưa có lệnh nào cài hết một lần. MPL-2.0 cho gắn vào phần mềm bán ra, chỉ khi sửa mã của nó thì phần sửa phải công bố. Ghostscript có giấy phép riêng, xem kỹ nếu định gói chung.

### PaddleOCR

**Hợp với:** người biết Python, đọc ảnh số lượng lớn.

Một mô hình PP-OCRv6 đọc được 50 thứ tiếng, danh sách của PP-OCRv6 có mã `vi`. Mô hình chia ba cỡ, từ 1,5 triệu tới 34,5 triệu tham số, máy yếu thì lấy cỡ nhỏ.

Cài xong gói paddleocr chưa chạy được ngay, phải thêm PaddlePaddle hoặc Transformers để nạp mô hình. Tài liệu có nhắc chữ viết tay, nhưng đoạn đó nói về tiếng Trung, tiếng Anh, tiếng Nhật, không thấy tiếng Việt. Ai cần đọc sổ tay viết bút thì đừng vội tin phần này.

### EasyOCR

**Hợp với:** người mới tập Python, ảnh chữ in.

Hơn 80 thứ tiếng, gọi bằng vài dòng lệnh, lần đầu tự tải mô hình về máy. Máy không nối mạng thì tải tay rồi chép vào. Chữ viết tay còn nằm trong mục sắp làm của dự án.

Bản phát hành gần nhất đã hơn hai năm, dù mã vẫn có người sửa tới tháng 11/2026. Trang tải mô hình không ghi giấy phép riêng. Định gắn vào phần mềm đem bán thì nên hỏi hãng một câu cho chắc.

### VietOCR của pbcquoc

**Hợp với:** nhóm tự huấn luyện máy đọc chữ Việt.

Trùng tên với một phần mềm VietOCR khác, loại có cửa sổ bấm chuột, chạy bằng Tesseract. Món trong bài là thư viện Python của pbcquoc, hướng dẫn viết bằng tiếng Việt, đọc cả chữ đánh máy lẫn chữ viết tay. Mô hình có sẵn học từ 10 triệu ảnh. Trên bộ ảnh đó, tác giả tự đo được khoảng 0,88 khi tính đúng trọn câu. Apache-2.0 được ghi cho thư viện, riêng mô hình tải kèm thì không thấy nhắc.

Cấu hình mặc định ép ảnh về chiều cao 32 điểm ảnh, tức cỡ một dòng chữ. In-Phong chưa thấy tài liệu nói nó tự tìm chữ trong cả trang, nên bạn cần một công cụ khác cắt dòng trước. Định huấn luyện thêm cho dự án thật thì tác giả khuyên có từ 20.000 mẫu.

### Surya

**Hợp với:** tiệm nhỏ cần đọc trang nhiều bảng.

Giấy phép mô hình có ba chặn: doanh thu năm trước trên 5 triệu USD, đã gọi vốn trên 5 triệu USD, hoặc làm sản phẩm cạnh tranh với hãng. Dính một cái là phải xin giấy phép riêng. Việc cá nhân và nghiên cứu được nới hai chặn đầu, còn chặn thứ ba thì không. Văn bản cũng đòi ghi công hãng kèm theo kết quả đọc ra, và áp luôn giấy phép này lên kết quả đó, nên đọc hết trước khi đưa vào việc của công ty.

Hãng khá thẳng về tiếng Việt: bài kiểm riêng của họ đạt 63,6%, trong khi tiếng Anh 90,3%. Số này chấm chung cả chữ, bảng và bố cục, không phải tỷ lệ chữ đúng. Surya làm cho tài liệu, ảnh chụp ngoài đường không phải mục tiêu của họ. Muốn chạy còn phải dựng Docker cho card NVIDIA, hoặc cài llama-server nếu chỉ có CPU.

### Vintern-1B v3.5

**Hợp với:** người học, nghiên cứu tài liệu tiếng Việt.

Đây là mô hình đọc hình của nhóm 5CD-AI, thẻ giới thiệu mạnh về hóa đơn, văn bản luật, chữ viết tay và bảng. Nghe rất đúng thứ shop cần.

Tiếc là từ tháng 11/2026 giấy phép đổi từ MIT sang CC BY-NC 4.0, chỉ cho việc phi thương mại. Lý do nằm ở một phần dữ liệu chữ viết tay có điều kiện như vậy. Bài viết cũ có thể còn ghi MIT, bạn tin trang của nhóm tác giả thôi.

## Chọn nhanh theo nhu cầu

- Chép chữ từ ảnh chụp rõ, chữ in: Tesseract.
- Có cả thùng PDF scan muốn tìm theo tên: OCRmyPDF.
- Đọc hàng ngàn ảnh, có người viết code: PaddleOCR.
- Mới tập, muốn ít dòng lệnh: EasyOCR.
- Chữ viết tay tiếng Việt, chịu khó huấn luyện: VietOCR của pbcquoc.
- Trang có bảng, công ty dưới cả hai mốc 5 triệu USD: Surya, sau khi đọc hết giấy phép.
- Làm đề tài ở trường: Vintern-1B.

Nếu file PDF của bạn bôi đen chép chữ được sẵn thì không cần món nào ở đây. Lúc đó việc cần làm là đổi PDF sang dạng chữ gọn như Markdown, một nhóm công cụ khác.

## Liên quan gì tới bạn

Shop có nhiều thứ nằm trong ảnh: phiếu nhập hàng, hóa đơn nhà cung cấp, bảng giá chụp từ Zalo. Cho máy đọc thì đỡ gõ lại. Chạy trên máy mình còn được một cái lợi nữa: hóa đơn và giấy tờ của khách không phải đưa lên trang web lạ. Mạng chỉ cần lúc tải phần mềm và mô hình.

Chữ máy đọc ra phải dò lại, nhất là mấy chỗ này:

- Số tiền, số lượng, số nhà. Số 1 với số 7, dấu chấm với dấu phẩy rất dễ lẫn.
- Dấu hỏi, dấu ngã và tên riêng.
- Chữ nằm sát mép giấy hoặc bị bóng tay che.

Chụp cho tử tế thì đỡ công sửa nhất. Để giấy phẳng, đủ sáng, máy song song với mặt giấy. Trước khi làm cả xấp, lấy 10 tờ thật của shop cho chạy thử, đếm xem phải sửa bao nhiêu chỗ. Sửa nhiều quá thì gõ tay còn nhanh hơn.

Làm phần mềm bán cho người khác thì lưu lại bản chụp trang giấy phép kèm ngày tải. Chuyện Vintern-1B đổi từ MIT sang cấm thương mại cho thấy tờ giấy đó có thể khác đi sau vài tháng.

## Nguồn

- [Tesseract – Trang GitHub](https://github.com/tesseract-ocr/tesseract): giấy phép, không có giao diện, chính sách riêng tư (xem ngày 01/01/2027).
- [Tesseract – Releases](https://github.com/tesseract-ocr/tesseract/releases): bản 5.5.6, bộ cài Windows chưa ký số (xem ngày 01/01/2027).
- [Tesseract – Bảng dữ liệu ngôn ngữ](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html): gói vie (xem ngày 01/01/2027).
- [Tesseract – Installation](https://tesseract-ocr.github.io/tessdoc/Installation.html): cách thêm gói ngôn ngữ (xem ngày 01/01/2027).
- [Tesseract – tessdata_fast](https://github.com/tesseract-ocr/tessdata_fast): giấy phép của bộ chữ (xem ngày 01/01/2027).
- [Tesseract – Phần mềm của bên thứ ba](https://tesseract-ocr.github.io/tessdoc/User-Projects-%E2%80%93-3rdParty.html): các món có cửa sổ, trong đó có VietOCR (xem ngày 01/01/2027).
- [OCRmyPDF – Trang GitHub](https://github.com/ocrmypdf/OCRmyPDF): giấy phép, thêm lớp chữ vào PDF (xem ngày 01/01/2027).
- [OCRmyPDF – Hướng dẫn cài](https://github.com/ocrmypdf/OCRmyPDF/blob/main/docs/installation.md): các món phải cài trên Windows (xem ngày 01/01/2027).
- [PyPI – ocrmypdf](https://pypi.org/project/ocrmypdf/): số bản, ngày (xem ngày 01/01/2027).
- [PaddleOCR – Trang GitHub](https://github.com/PaddlePaddle/PaddleOCR): giấy phép, 50 thứ tiếng, cỡ mô hình (xem ngày 01/01/2027).
- [PaddleOCR – Tài liệu OCR](https://www.paddleocr.ai/latest/en/version3.x/pipeline_usage/OCR.html): mã vi, phần nói về chữ viết tay (xem ngày 01/01/2027).
- [PaddleOCR – Installation](https://www.paddleocr.ai/latest/en/version3.x/installation.html): bộ chạy mô hình phải cài thêm (xem ngày 01/01/2027).
- [PaddleOCR – Releases](https://github.com/PaddlePaddle/PaddleOCR/releases): bản 3.8.0 (xem ngày 01/01/2027).
- [PP-OCRv6 – Thẻ mô hình](https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec): mô hình Apache-2.0 (xem ngày 01/01/2027).
- [EasyOCR – Trang chính](https://www.jaided.ai/easyocr/): danh sách ngôn ngữ (xem ngày 01/01/2027).
- [EasyOCR – Model Hub](https://www.jaided.ai/easyocr/modelhub/): trang tải mô hình, không ghi giấy phép riêng (xem ngày 01/01/2027).
- [EasyOCR – Trang GitHub](https://github.com/JaidedAI/EasyOCR): giấy phép, chữ viết tay, chạy CPU (xem ngày 01/01/2027).
- [EasyOCR – Releases](https://github.com/JaidedAI/EasyOCR/releases): bản 1.7.2 (xem ngày 01/01/2027).
- [VietOCR của pbcquoc – Trang GitHub](https://github.com/pbcquoc/vietocr): giấy phép, chữ viết tay, số đo của tác giả (xem ngày 01/01/2027).
- [VietOCR của pbcquoc – Bài giới thiệu](https://pbcquoc.github.io/vietocr/): số mẫu nên có khi huấn luyện (xem ngày 01/01/2027).
- [VietOCR của pbcquoc – Cấu hình gốc](https://raw.githubusercontent.com/pbcquoc/vietocr/master/config/base.yml): cỡ ảnh, loại máy mặc định (xem ngày 01/01/2027).
- [Surya – Trang GitHub](https://github.com/datalab-to/surya): giấy phép mã, cách chạy, phạm vi tài liệu (xem ngày 01/01/2027).
- [Surya – Giấy phép mô hình](https://github.com/datalab-to/surya/blob/HEAD/MODEL_LICENSE): mốc 5 triệu USD, điều cấm cạnh tranh (xem ngày 01/01/2027).
- [Surya – Benchmarks](https://github.com/datalab-to/surya/blob/master/docs/benchmarks.md): số đo tiếng Việt, tiếng Anh (xem ngày 01/01/2027).
- [Surya – Releases](https://github.com/datalab-to/surya/releases): bản 0.24.1 (xem ngày 01/01/2027).
- [Vintern-1B v3.5 – Thẻ mô hình](https://huggingface.co/5CD-AI/Vintern-1B-v3_5): đổi giấy phép, việc mô hình làm được (xem ngày 01/01/2027).
