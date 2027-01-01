---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Chuyển PDF sang Markdown cho AI đọc: 7 công cụ mã nguồn mở
duong_dan: chuyen-pdf-sang-markdown
tu_khoa: chuyển PDF sang Markdown
mo_ta: So 7 công cụ mã nguồn mở chuyển PDF sang Markdown ngay trên máy: giấy phép, bản mới nhất, máy cần gì, có đọc PDF scan và tiếng Việt không.
sapo: Bảy công cụ chuyển PDF sang Markdown này chạy trên máy bạn, phần lớn phải gõ lệnh, không có trang web để thả tệp. PDF xuất từ Word thì xem MarkItDown; PDF nhiều bảng hoặc bản scan thì xem Docling.
ngay_dang: 2027-02-10
dang_luc: 2027-02-10T07:00+07:00
anh_alt: Ảnh bìa bài so công cụ chuyển PDF sang Markdown cho AI đọc
---
## Chuyển PDF sang Markdown: bảng so 7 công cụ

Markdown là tệp chữ thường, có dấu `#` đánh tiêu đề và bảng kẻ bằng ký tự. AI đọc tệp này thì thấy được đâu là mục, đâu là bảng.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Giấy phép phần mềm | Bản mới nhất | Máy cần gì | PDF scan và tiếng Việt | Vướng ở đâu |
|---|---|---|---|---|---|
| [MarkItDown](https://github.com/microsoft/markitdown) | MIT | 0.1.10, 03/12/2026 | Python 3.10 tới 3.14 | Scan cần plugin gọi AI; tiếng Việt chưa thấy ghi | Chưa khai AI thì trang scan bị bỏ qua |
| [Docling](https://github.com/docling-project/docling) | MIT | 2.159.2, 23/12/2026 | Python 3.10; Windows, macOS, Linux | Có sẵn OCR, có mã tiếng Việt | Quên khai tiếng, OCR dễ đọc theo chữ Trung |
| [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf) | Apache 2.0 | 2.7.0, 17/12/2026 | Java 11, Python 3.11; không cần GPU | Bật chế độ hybrid; có mã tiếng Việt | Chỉ nhận PDF, không nhận Word, Excel |
| [MinerU](https://github.com/opendatalab/MinerU) | MinerU Open Source License | 4.5.8, 30/12/2026 | Python 3.11; chạy được bằng CPU | Nhật ký bản 2.7 ghi 109 tiếng, không kể tên tiếng Việt | Phần thư viện bật sẵn gửi thống kê |
| [Marker](https://github.com/datalab-to/marker) | Apache 2.0 | 2.2.1, 07/12/2026 | Python 3.10; CPU chạy chế độ nhanh | Có; ghi đọc được dấu thanh tiếng Việt | Mô hình giới hạn công ty trên 5 triệu USD |
| [PyMuPDF](https://github.com/pymupdf/PyMuPDF) | AGPL v3 hoặc mua giấy phép | 2.3, 18/12/2026 | Python 3.11; không cần GPU | Phải cài thêm OCR và gói tiếng Việt | Phải viết vài dòng Python |
| [olmOCR](https://github.com/allenai/olmocr) | Apache 2.0 | 0.4.27, 12/03/2026 | Card NVIDIA 12 GB, trống 30 GB | Mạnh ở scan; mô hình ghi tiếng Anh | Hướng dẫn cài viết cho Ubuntu, Debian |

## Xếp theo tiêu chí nào

Câu hỏi đầu tiên là máy Windows không có card đồ họa rời có chạy được không. olmOCR đòi card NVIDIA nên đứng cuối. Kế đến là có lệnh gõ sẵn không: PyMuPDF bắt viết mã nên đứng thứ sáu.

Năm món còn lại xếp theo giấy phép. MarkItDown, Docling và OpenDataLoader PDF dùng giấy phép phổ biến, không đặt mức doanh thu. MinerU có điều khoản riêng nhưng ngưỡng rất cao, Marker có ngưỡng thấp hơn. Trong nhóm ba món đầu, MarkItDown cần cài ít nhất, OpenDataLoader PDF phải có thêm Java.

Thông tin lấy ngày 01/01/2027. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món. Chưa cài món nào nên bài không nói món nào ra chữ đúng hơn.

## Từng công cụ hợp việc gì

### MarkItDown

**Hợp với:** PDF xuất từ Word, không phải bản scan.

Đây là món của Microsoft, gõ một dòng `markitdown baocao.pdf -o baocao.md` là có tệp. Nó nhận luôn Word, Excel, PowerPoint, trang HTML và sách EPUB. Hãng ghi các bộ chuyển sẵn có chạy tại máy. Mô tả ảnh, chép lời từ âm thanh thì phải gọi dịch vụ trên mạng; bật tùy chọn Azure là tệp lên máy chủ Microsoft và bị tính tiền. Chỗ dễ hụt là hợp đồng scan: thiếu mô hình AI thì plugin bỏ qua phần đọc ảnh mà không báo lỗi. Mở tệp `.md` ra thấy trống trang nào thì đổi công cụ cho tệp đó.

### Docling

**Hợp với:** PDF nhiều bảng, nhiều cột.

Docling khởi đầu ở phòng nghiên cứu IBM tại Zurich, nay thuộc quỹ LF AI & Data. Gõ `docling baocao.pdf` là ra tệp, lần đầu máy tự tải mô hình nên phải có mạng. Xong bước đó thì chạy được trên máy ngắt mạng hẳn, theo trang hỏi đáp của dự án. Bản scan tiếng Việt cần thêm `--ocr-lang iso:vi`. Quên thì RapidOCR, bộ đọc chữ hay được chọn trên Windows, sẽ đọc theo chữ Trung giản thể. Ai chỉ có vài tệp chữ đơn giản thì khỏi cần món này, vì phải tải thêm mô hình mà chưa chắc dùng tới.

### OpenDataLoader PDF

**Hợp với:** tài liệu phải giữ kín trong máy.

Trang dự án viết rõ tài liệu không rời khỏi môi trường của bạn. Nó còn lọc chữ ẩn trong PDF, loại chữ mắt người không thấy mà AI vẫn đọc và có thể làm theo. Chế độ thường chỉ dùng CPU. Bảng rối hoặc bản scan thì bật chế độ hybrid, tức một máy chủ nhỏ ngay trên máy, cần khoảng 2 tới 4 GB RAM và 1 tới 2 GB ổ cứng cho mô hình; phần đọc chữ dùng EasyOCR, khai `vi` cho tiếng Việt. Máy công ty cấm cài Java thì bỏ qua món này. Điểm so sánh trên trang là hãng tự đo.

### MinerU

**Hợp với:** sách, giáo trình, bài báo khoa học.

MinerU có hai lệnh gần giống nhau, chọn nhầm là thiếu trang. `mineru parse` mặc định chỉ lấy 10 trang đầu, còn `mineru-kit parse` lấy hết. Lần đầu chạy, máy tải mô hình chừng 2 tới 3 GB. Con số 109 ngôn ngữ là của bản 2.7 cuối năm 2025, tài liệu bản 4.5 chưa thấy nhắc lại. Nếu dùng phần thư viện tài liệu, phần này tự gửi thống kê về hãng; hãng ghi không kèm nội dung hay tên tệp, tắt bằng `mineru telemetry disable`. Máy yếu, ổ cứng gần đầy thì nên xem MarkItDown trước.

### Marker

**Hợp với:** người thích bấm trong trình duyệt.

Ngoài lệnh `marker_single`, Marker có sẵn màn hình mở bằng `marker_gui`, chạy ngay trên máy. Máy không có GPU dùng chế độ nhanh; muốn chế độ cân bằng trên card NVIDIA thì phải cài thêm Docker. Tùy chọn `--use_llm` gửi nội dung tới Gemini hay AI khác, mặc định tắt. Chế độ nhanh đọc scan bằng mô hình Indra, chế độ cân bằng dùng Surya 2.5. Hãng tự chấm Surya đạt 63,6% với tài liệu tiếng Việt, tiếng Anh 90,3%; điểm này gồm cả bảng và bố cục. Công ty có doanh thu lớn phải đọc mục giấy phép bên dưới trước khi cài.

### PyMuPDF

**Hợp với:** người biết chút Python, cần tự động hóa.

Nhiều bài hướng dẫn cũ bảo cài PyMuPDF4LLM. Kho đó giờ chỉ còn gói rỗng, phần chuyển Markdown đã nhập vào PyMuPDF bản 2, nên cứ cài thẳng PyMuPDF rồi gọi `to_markdown()`. Hãng ghi không gửi dữ liệu đi đâu, mạng chỉ cần lúc cài. Trang scan cho kết quả rỗng nếu chưa gắn bộ OCR; dùng Tesseract thì tải thêm gói `vie`. Viết phần mềm đóng mã để bán thì cân nhắc kỹ: theo Artifex, ứng dụng máy chủ dùng bản AGPL phải công khai mã, không muốn vậy thì mua giấy phép.

### olmOCR

**Hợp với:** kho tài liệu scan lớn, có card mạnh.

Viện Ai2 làm olmOCR để đọc trang scan, công thức và chữ viết tay. Nó dùng mô hình 7 tỷ tham số, nên một chiếc laptop văn phòng không kham nổi. Ai dùng Windows cũng sẽ tốn công, vì trang dự án chỉ hướng dẫn Ubuntu, Debian hoặc Docker. Bạn có thể trỏ nó sang máy chủ thuê ngoài, khi đó trang tài liệu rời khỏi máy. Bản mới nhất ra từ tháng 3/2026, lâu nhất trong bảy món.

## Giấy phép phần mềm khác giấy phép mô hình

Cột giấy phép trong bảng chỉ nói về phần mã. Mô hình tải kèm có giấy tờ riêng:

- **Docling:** mô hình bố cục Heron ghi Apache 2.0, bộ docling-models ghi CDLA-Permissive-2.0 và Apache 2.0. Dự án nhắc người dùng xem giấy phép từng mô hình.
- **OpenDataLoader PDF:** chế độ thường chạy bằng Java. Chế độ hybrid nạp mô hình của Docling, nên xem theo dòng trên.
- **MinerU:** bộ mô hình nhỏ 4.5 ghi Apache 2.0. Chế độ mặc định cho PDF còn tải thêm một mô hình lớn ở kho khác, tra giấy phép ngay kho đó. Phần mềm thì phải xin phép riêng khi vượt 100 triệu người dùng hoặc 20 triệu USD doanh thu mỗi tháng. Mở dịch vụ online cho người khác phải ghi rõ có dùng MinerU.
- **Marker:** mã Apache 2.0, trọng số (tệp mô hình) theo bản OpenRAIL-M sửa đổi. Công ty có doanh thu năm trước hoặc vốn gọi được trên 5 triệu USD không được dùng trọng số để kinh doanh. Làm sản phẩm cạnh tranh với Datalab cũng bị cấm. Văn bản còn có điều về ghi công và chia sẻ lại áp cho cả kết quả, nên đọc kỹ trước khi đưa vào sản phẩm bán.
- **PyMuPDF:** mã theo AGPL hoặc giấy phép mua. Trang dự án không nêu giấy phép riêng cho phần phân tích bố cục.
- **olmOCR:** mô hình 7B ghi Apache 2.0, kèm câu dành cho nghiên cứu và giáo dục theo hướng dẫn dùng có trách nhiệm của Ai2.

Đây là phần tóm tắt, không thay được tư vấn pháp lý.

## Chọn nhanh theo nhu cầu

- Vài tệp PDF chữ, cộng thêm Word và Excel: MarkItDown.
- Báo cáo nhiều bảng hoặc bản scan tiếng Việt: Docling, nhớ khai `iso:vi`.
- Hồ sơ không được rời máy, có lo chữ ẩn: OpenDataLoader PDF.
- Muốn có màn hình để bấm: Marker, sau khi xem giấy phép mô hình.
- Nhúng vào mã Python của mình: PyMuPDF.
- Chỉ cần hỏi đáp một tệp, không cần tệp Markdown: xem bài [AI tóm tắt PDF](/cong-nghe-ai/ai-tom-tat-pdf/), ở đó là các trang web nhận tệp tải lên.
- Chỉ cần lấy chữ từ ảnh, giấy tờ chụp bằng điện thoại: xem bài [OCR tiếng Việt](/cong-nghe-ai/ocr-tieng-viet/).

## Liên quan gì tới bạn

Hợp đồng, bảng lương, hồ sơ khách hàng có số căn cước và số điện thoại. Chuyển ngay trên máy thì bước này không phải gửi cho ai. Dù vậy, lúc dán tệp `.md` vào một chatbot trên mạng, nội dung vẫn đi ra ngoài. Muốn kín từ đầu tới cuối thì mở tệp bằng [AI chạy trong máy](/cong-nghe-ai/chay-ai-local/).

Cách thử ít tốn công: lấy một tệp ba trang, gồm một trang chữ, một trang có bảng giá và một trang scan có dấu đỏ. Chuyển xong, soát ba chỗ:

1. Dấu tiếng Việt, nhất là ữ, ợ, ặ.
2. Số tiền trong bảng có nằm đúng cột không.
3. Trang scan có ra chữ hay để trống.

Sai ở số tiền thì đừng cho AI cộng sổ từ tệp đó.

## Nguồn

- [Microsoft – MarkItDown](https://github.com/microsoft/markitdown): giấy phép, lệnh, phần chạy tại máy (xem ngày 01/01/2027).
- [MarkItDown – Các bản phát hành](https://github.com/microsoft/markitdown/releases): số bản, ngày (xem ngày 01/01/2027).
- [Docling – Trang dự án](https://github.com/docling-project/docling): giấy phép, hệ điều hành, số bản (xem ngày 01/01/2027).
- [Docling – Hỏi đáp](https://docling-project.github.io/docling/faq/): chạy trên máy ngắt mạng (xem ngày 01/01/2027).
- [Docling – Cách chọn OCR](https://docling-project.github.io/docling/concepts/OCR/): ngôn ngữ mặc định, cách khai `iso:` (xem ngày 01/01/2027).
- [Docling – Bộ máy OCR](https://docling-project.github.io/docling/concepts/OCR_native/): mã tiếng Việt (xem ngày 01/01/2027).
- [Docling – Mô hình Heron](https://huggingface.co/docling-project/docling-layout-heron): giấy phép mô hình (xem ngày 01/01/2027).
- [Docling – docling-models](https://huggingface.co/docling-project/docling-models): giấy phép mô hình (xem ngày 01/01/2027).
- [OpenDataLoader PDF – Trang dự án](https://github.com/opendataloader-project/opendataloader-pdf): giấy phép, yêu cầu máy, dữ liệu (xem ngày 01/01/2027).
- [OpenDataLoader – Chế độ hybrid](https://opendataloader.org/docs/hybrid-mode): RAM cần có, OCR (xem ngày 01/01/2027).
- [EasyOCR – Danh sách ngôn ngữ](https://www.jaided.ai/easyocr/): mã tiếng Việt (xem ngày 01/01/2027).
- [MinerU – Trang dự án](https://github.com/opendatalab/MinerU): giấy phép, số bản, lệnh (xem ngày 01/01/2027).
- [MinerU – Bắt đầu nhanh](https://opendatalab.github.io/MinerU/quick_start/): thống kê gửi đi và cách tắt (xem ngày 01/01/2027).
- [MinerU – Nhật ký thay đổi](https://opendatalab.github.io/MinerU/reference/changelog/): OCR 109 ngôn ngữ (xem ngày 01/01/2027).
- [MinerU – Các kho mô hình](https://opendatalab.github.io/MinerU/usage/model_source/): mô hình nhỏ và mô hình lớn (xem ngày 01/01/2027).
- [MinerU – Mô hình 4.5 ONNX](https://huggingface.co/opendatalab/MinerU-4.5_models_onnx): giấy phép mô hình (xem ngày 01/01/2027).
- [Datalab – Marker](https://github.com/datalab-to/marker): giấy phép mã và trọng số, chế độ chạy (xem ngày 01/01/2027).
- [Datalab – Indra](https://github.com/datalab-to/indra): dấu thanh tiếng Việt (xem ngày 01/01/2027).
- [Datalab – Bảng đo Surya](https://github.com/datalab-to/surya/blob/master/docs/benchmarks.md): điểm tiếng Việt, tiếng Anh (xem ngày 01/01/2027).
- [PyMuPDF – Trang dự án](https://github.com/pymupdf/PyMuPDF): số bản, yêu cầu máy, dữ liệu (xem ngày 01/01/2027).
- [PyMuPDF4LLM – Kho cũ](https://github.com/pymupdf/pymupdf4llm): thông báo đã nhập vào PyMuPDF (xem ngày 01/01/2027).
- [PyMuPDF – Hướng dẫn cài](https://github.com/pymupdf/PyMuPDF/blob/main/docs/installation.rst): cài thêm OCR, gói tiếng (xem ngày 01/01/2027).
- [Tesseract – Bảng ngôn ngữ](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html): gói `vie` (xem ngày 01/01/2027).
- [Artifex – Giấy phép](https://artifex.com/licensing): điều kiện AGPL và bản thương mại (xem ngày 01/01/2027).
- [Ai2 – olmOCR](https://github.com/allenai/olmocr): yêu cầu card, cách cài, số bản (xem ngày 01/01/2027).
- [Ai2 – Thẻ mô hình olmOCR](https://huggingface.co/allenai/olmOCR-2-7B-1025-FP8): giấy phép, ngôn ngữ (xem ngày 01/01/2027).
