---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Chạy AI local trên máy tính: 8 phần mềm miễn phí
duong_dan: chay-ai-local
tu_khoa: chạy AI local
mo_ta: So 8 phần mềm miễn phí để chạy AI local trên Windows: món nào mở mã, món nào có tiếng Việt, món nào mặc định mở cổng cho cả mạng Wi-Fi.
sapo: Muốn chạy AI local trên Windows mà không gõ lệnh, xem Jan (mở mã) hoặc LM Studio (miễn phí, không mở mã), cả hai có giao diện tiếng Việt. Jan bật sẵn tìm web, muốn kín thì tắt. Cần nối AI với phần mềm khác thì xem Ollama.
ngay_dang: 2027-02-04
dang_luc: 2027-02-04T19:00+07:00
anh_alt: Ảnh bìa bài so phần mềm chạy AI local trên máy tính Windows
---
## Chạy AI local: bảng so 8 phần mềm

Chạy AI local là tải mô hình về ổ cứng rồi cho máy mình tự tính câu trả lời. Không ai thu tiền theo lượt hỏi, đổi lại máy phải đủ RAM và thường trả lời chậm hơn bản trên mạng.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Cách dùng trên Windows | Giấy phép phần mềm | Bản mới nhất | Vướng ở đâu | Ai vào được lúc mới cài |
|---|---|---|---|---|---|
| [Jan](https://www.jan.ai/) | Cửa sổ chat, có tiếng Việt | Apache 2.0, mở mã | 0.8.8, tháng 10/2026 | Tìm web bật sẵn, muốn kín phải tắt | Chỉ máy này |
| [LM Studio](https://lmstudio.ai/download) | Cửa sổ chat, có tiếng Việt | Không mở mã, miễn phí | 0.4.32, tháng 12/2026 | Hãng khuyên RAM từ 16 GB | Chỉ máy này |
| [Ollama](https://ollama.com/download/windows) | Ứng dụng kèm dòng lệnh | MIT, mở mã | 0.40.26, tháng 12/2026 | Mô hình mây nằm chung chỗ với mô hình local | Chỉ máy này |
| [llama.cpp](https://llama.app) | App Llama, chat trong trình duyệt | MIT, mở mã | 1.3.0, tháng 12/2026 | App ghi Windows 11; máy khác dùng dòng lệnh | Chỉ máy này |
| [TextGen](https://github.com/oobabooga/textgen) | Giải nén rồi mở cửa sổ | AGPL 3.0, mở mã | 4.9, tháng 5/2026 | Tự tìm và chép file mô hình | Chỉ máy này |
| [KoboldCpp](https://koboldcpp.net) | Một file .exe, chat trong trình duyệt | AGPL 3.0, mở mã | 1.127.1, tháng 12/2026 | Phải tự khóa cổng mạng; có web giả | Cả máy khác cùng mạng |
| [llamafile](https://github.com/mozilla-ai/llamafile) | Chạy file trong cửa sổ lệnh | Apache 2.0, mở mã | 0.10.7, tháng 12/2026 | Windows không chạy file trên 4 GB | Chỉ máy này |
| [LocalAI](https://localai.io/download/) | Lệnh PowerShell hoặc app thử nghiệm | MIT, mở mã | 5.3.1, tháng 12/2026 | App Windows còn ghi thử nghiệm | Bản lệnh: cả máy khác cùng mạng |

## Xếp theo tiêu chí nào

Món càng ít việc phải làm trước câu chat đầu tiên trên Windows thì càng đứng trên. Hai dòng đầu là cửa sổ chat có tiếng Việt, trong đó Jan đứng trước vì mở mã. Ba dòng kế cũng có cửa sổ hoặc app, nhưng chưa thấy hãng ghi tiếng Việt, và bạn phải tự lo thêm vài bước. Ba dòng cuối cần chỉnh cổng mạng, đổi tên file hoặc gõ lệnh.

Thứ tự này không nói món nào trả lời hay hơn. Câu trả lời hay dở do mô hình bạn tải. Thông tin xem ngày 01/01/2027. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món.

## Từng phần mềm: dễ ở đâu, kẹt ở đâu

### Jan

**Hợp với:** người mới, muốn phần mềm mở mã.

Lần mở đầu tiên, Jan tự tải một mô hình mặc định, xong là gõ được. Hãng đòi Windows 10 trở lên, RAM ít nhất 8 GB, khuyên 16 GB, trống 10 GB ổ cứng. Chip phải có AVX2, tức Intel từ khoảng 2013 hoặc AMD từ khoảng 2015. Jan hỏi ngay lúc mở lần đầu có cho đếm lượt dùng hay không, và nói không đọc đoạn chat. Bản tiếng Việt còn vài chỗ để tiếng Anh. Tìm web đang bật sẵn, mô hình biết dùng công cụ có thể tự gửi câu tìm ra ngoài. Muốn mọi thứ ở lại máy thì vào Cài đặt (Settings) > Web Search tắt đi, cũng đừng nối khóa của OpenAI hay Anthropic vào.

### LM Studio

**Hợp với:** máy RAM 16 GB, thích chọn mô hình bằng chuột.

Trang tải giờ có hai thứ: Bionic và LM Studio. Bảng trên tả LM Studio, ứng dụng chat quen thuộc; Bionic là trợ lý làm việc, có gói mây trả tiền từ 20 USD/tháng. Điều khoản coi mã nguồn là bí mật kinh doanh, cho dùng cá nhân và nội bộ công ty, cấm phân phối lại hay đem làm dịch vụ cho bên khác. Chạy mô hình đã tải về thì chat và tài liệu ở lại máy. Hãng vẫn nhận phiên bản app, hệ điều hành, địa chỉ IP khi kiểm cập nhật, cùng từ khóa tìm mô hình đã ẩn danh. Cơ quan bắt buộc phần mềm mở mã thì bỏ qua món này.

### Ollama

**Hợp với:** người muốn nối AI với phần mềm khác.

Cài không cần quyền quản trị, chiếm ít nhất 4 GB chưa tính mô hình, rồi nằm chạy nền. Nhiều ứng dụng khác gọi được nó qua địa chỉ trong máy. Chỗ dễ nhầm là mô hình có đuôi `:cloud`: chọn trúng thì câu hỏi đi lên máy chủ của hãng. Muốn chặn hẳn, đặt biến môi trường `OLLAMA_NO_CLOUD` bằng 1 rồi mở lại. Máy có bộ nhớ card dưới 24 GB được đặt sẵn khoảng nhớ 4.000 token, nên dán tài liệu dài vào là nó quên phần đầu; kéo thanh độ dài trong phần cài đặt lên thì tốn thêm RAM.

### llama.cpp

**Hợp với:** máy Windows 11 cần thứ thật nhẹ.

Bản gốc phải gõ lệnh mới bật được. Nay nhóm làm ra nó có thêm app tên Llama nằm ở khay hệ thống, file tải 1 MB, mở lên mới lấy phần lõi về. App gợi ý mô hình vừa với máy và tự nhả bộ nhớ sau 5 phút không dùng. Bấm Open chat là khung chat hiện trong trình duyệt. Máy Windows 10 thì còn bản dòng lệnh. Số 1.3.0 trong bảng là của phần lõi, app đánh số riêng. Cũng chính phần lõi này nằm bên trong Jan, LM Studio, TextGen, KoboldCpp và llamafile, nên mấy món đó khác nhau nhiều nhất ở giao diện và cách cài.

### TextGen

**Hợp với:** người chịu tự đi tìm file mô hình.

Tên cũ là text-generation-webui. Tải file zip, giải nén, bấm đúp `textgen` là cửa sổ mở. Bản chỉ chạy bằng chip nặng 319 MB. Hãng ghi không thu thập gì, không tự gọi ra ngoài tìm bản mới. Đọc được PDF và file Word đính kèm. Phần khó nằm ở khâu mô hình: bạn phải lên Hugging Face lấy file đuôi .gguf rồi chép vào thư mục `user_data/models`. Bản gần nhất ra từ tháng 5/2026, thưa hơn các món còn lại, mô hình vừa ra mắt có thể chưa chạy được.

### KoboldCpp

**Hợp với:** người viết truyện, chơi nhập vai.

Một file duy nhất, khỏi cài. Máy không có card NVIDIA lấy bản nocuda 87 MB, máy đời cũ lấy bản oldpc. Ngoài chat còn có phần tạo ảnh, đọc thành tiếng. Trước khi bấm Launch, vào thẻ Network, gõ `127.0.0.1` vào ô Host; để trống thì máy khác cùng mạng có thể mở khung chat của bạn. Nhóm phát triển cảnh báo koboldcpp.com và koboldcpp.cc là trang giả. Chỉ lấy file từ GitHub của họ hoặc koboldcpp.net.

### llamafile

**Hợp với:** ai cần một file, chép đi là chạy.

Mozilla.ai gói luôn mô hình và phần chạy vào một file. Trên Windows bạn thêm đuôi `.exe` vào tên file rồi chạy từ cửa sổ lệnh, hoặc mở `localhost:8080` để chat trong trình duyệt. File mẫu nhỏ nhất nặng 1,77 GB. Mô hình lớn hơn 4 GB phải tải rời, rồi chỉ đường dẫn bằng lệnh. Lớp rào tự giới hạn quyền của nó chỉ có trên Linux và OpenBSD, lên Windows thì không hoạt động. Ai ngại cửa sổ đen nên quay lại hai món đầu bảng.

### LocalAI

**Hợp với:** nhóm có người rành máy chủ.

Đây là bộ máy chủ AI cho cả nhóm, có tài khoản, phân quyền, chạy được cả ảnh và giọng nói. Riêng trên Windows, muốn chạy ngay tại máy thì hiện chỉ có phần llama.cpp, hãng ghi các phần khác chưa có. Cài bằng lệnh xong, nó nghe ở cổng 8080 trên mọi kết nối mạng và chưa đòi đăng nhập, hãng dặn đặt khóa trước khi cho người khác vào. App Windows thì chỉ mở trong máy, nhưng trang tải còn ghi thử nghiệm. Dùng một mình để chat thì món này thừa.

## Phần mềm mở mã, mô hình thì chưa chắc

Phần mềm mở mã không kéo theo mô hình cũng tự do. Ollama theo MIT, nhưng mô hình bạn tải trong đó có giấy phép riêng: có cái cho bán hàng thoải mái, có cái cấm dùng kiếm tiền. Trước khi đưa vào việc của shop hay công ty, mở trang của mô hình, tìm dòng License. Bài này chỉ so phần mềm; chọn mô hình nào là câu hỏi khác.

## Máy cỡ nào thì chạy nổi

KoboldCpp có bảng ước lượng dễ nhớ, tính với bản nén 4 bit và đoạn chat ngắn:

| Cỡ mô hình | RAM ít nhất |
|---|---|
| 3B (3 tỷ tham số) | 4 GB |
| 7B | 8 GB |
| 13B | 16 GB |

Đó là mức tối thiểu. Windows và trình duyệt cũng ăn RAM, nên bài này gợi ý máy 16 GB bắt đầu bằng cỡ 3B tới 8B. Máy đơ hoặc chữ nhả từng tiếng thì làm lần lượt: đóng bớt trình duyệt, đổi sang mô hình nhỏ hơn, bắt đầu đoạn chat mới. Vẫn chậm thì máy chưa hợp, đừng vội mua thêm đồ.

## Chọn nhanh theo nhu cầu

- Lần đầu thử, muốn giao diện tiếng Việt: Jan.
- Muốn lướt danh sách mô hình và chọn bằng chuột: LM Studio.
- Nối AI trong máy với ứng dụng khác: Ollama.
- Máy Windows 11, ổ cứng chật: app Llama của llama.cpp.
- Không muốn cài gì vào máy: TextGen hoặc KoboldCpp.
- Cả nhóm dùng chung một máy: LocalAI, có người lo phần khóa và mạng.

## Liên quan gì tới bạn

Hợp đồng, bảng lương, ảnh căn cước của khách là thứ nhiều người ngại dán lên chatbot trên mạng. Để AI chạy trong máy giải được chuyện đó, với điều kiện bạn giữ đủ ba điều: chọn mô hình local, tắt tìm web, không mở cổng ra ngoài.

Kiểm thử rất đơn giản. Tải xong mô hình thì ngắt Wi-Fi rồi hỏi một câu. Vẫn trả lời là nó đang chạy bằng máy bạn. Báo lỗi mạng thì nhiều khả năng bạn đang chọn nhầm mô hình mây. Cách này không cho biết tìm web đang bật hay tắt, phải mở cài đặt ra xem.

Wi-Fi quán cà phê, ký túc xá, văn phòng chung là chỗ nhiều người cùng một mạng. Windows mà hỏi có cho phần mềm qua tường lửa không, bấm Hủy (Cancel) nếu chỉ dùng một mình.

Thử tiếng Việt trước khi tin: đưa một đoạn văn bạn đã biết rõ nội dung, nhờ tóm tắt, rồi dò từng con số. Mô hình nhỏ hay bịa, kể cả khi câu chữ nghe trôi chảy.

## Nguồn

- [Jan – Cài trên Windows](https://docs.jan.ai/desktop/install/windows): Windows 10, RAM, AVX2, ổ cứng (xem ngày 01/01/2027).
- [Jan – Quickstart](https://docs.jan.ai/desktop/quickstart): tự tải mô hình mặc định, tìm web có sẵn (xem ngày 01/01/2027).
- [Jan – Web Search](https://docs.jan.ai/desktop/web-search): tìm web bật sẵn, chỗ tắt (xem ngày 01/01/2027).
- [Jan – Privacy](https://docs.jan.ai/desktop/privacy): hỏi trước khi đếm lượt dùng, không đọc chat (xem ngày 01/01/2027).
- [Jan – Local API Server](https://docs.jan.ai/desktop/api-server): mặc định 127.0.0.1 (xem ngày 01/01/2027).
- [Jan – Giấy phép](https://github.com/janhq/jan/blob/HEAD/LICENSE) và [các bản phát hành](https://github.com/janhq/jan/releases): Apache 2.0, bản 0.8.8 (xem ngày 01/01/2027).
- [Jan – Thư mục ngôn ngữ](https://github.com/janhq/jan/tree/HEAD/web-app/src/locales): có bản tiếng Việt (xem ngày 01/01/2027).
- [LM Studio – Yêu cầu máy](https://lmstudio.ai/docs/app/system-requirements): RAM 16 GB, AVX2 (xem ngày 01/01/2027).
- [LM Studio – Điều khoản](https://lmstudio.ai/app-terms): bản 23/08/2026, mã nguồn là bí mật kinh doanh, phạm vi được dùng (xem ngày 01/01/2027).
- [LM Studio – Quyền riêng tư](https://lmstudio.ai/app-privacy): dữ liệu nào hãng nhận (xem ngày 01/01/2027).
- [LM Studio – Ngôn ngữ](https://lmstudio.ai/docs/app/user-interface/languages): có tiếng Việt (xem ngày 01/01/2027).
- [LM Studio – Bản 0.4.32](https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.32) và [giá Bionic](https://lmstudio.ai/pricing): ngày ra, gói 20 USD (xem ngày 01/01/2027).
- [LM Studio – Mở cho mạng nội bộ](https://lmstudio.ai/docs/developer/core/server/serve-on-network): phải bật mới mở (xem ngày 01/01/2027).
- [Ollama – Windows](https://docs.ollama.com/windows): chỗ trống 4 GB, không cần quyền quản trị (xem ngày 01/01/2027).
- [Ollama – FAQ](https://docs.ollama.com/faq): 127.0.0.1, tắt phần mây, dữ liệu chạy trong máy (xem ngày 01/01/2027).
- [Ollama – Context length](https://docs.ollama.com/context-length): mức 4k mặc định (xem ngày 01/01/2027).
- [Ollama – Giấy phép](https://github.com/ollama/ollama/blob/HEAD/LICENSE) và [các bản phát hành](https://github.com/ollama/ollama/releases): MIT, bản 0.40.26 (xem ngày 01/01/2027).
- [llama.app](https://llama.app): app 1 MB cho Windows 11, nhả bộ nhớ sau 5 phút (xem ngày 01/01/2027).
- [Llama cho Windows – GitHub](https://github.com/ggml-org/Llama-Windows): giấy phép MIT, app tự tải phần lõi, Windows 11 (xem ngày 01/01/2027).
- [llama.cpp – GitHub](https://github.com/ggml-org/llama.cpp) và [bản 1.3.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.3.0): giấy phép MIT, ngày ra (xem ngày 01/01/2027).
- [llama.cpp – Tài liệu máy chủ](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md): mặc định 127.0.0.1 (xem ngày 01/01/2027).
- [TextGen – GitHub](https://github.com/oobabooga/textgen) và [các bản phát hành](https://github.com/oobabooga/textgen/releases): AGPL 3.0, không thu thập, bản 4.9 (xem ngày 01/01/2027).
- [TextGen – Tham số chạy](https://github.com/oobabooga/textgen/blob/main/modules/shared.py): phải thêm lệnh mới mở ra mạng (xem ngày 01/01/2027).
- [KoboldCpp – GitHub](https://github.com/LostRuins/koboldcpp) và [các bản phát hành](https://github.com/LostRuins/koboldcpp/releases): AGPL 3.0, cảnh báo trang giả, dung lượng file (xem ngày 01/01/2027).
- [KoboldCpp – Wiki](https://github.com/LostRuins/koboldcpp/wiki): bảng RAM, cổng mạng mặc định (xem ngày 01/01/2027).
- [llamafile – GitHub](https://github.com/mozilla-ai/llamafile) và [các bản phát hành](https://github.com/mozilla-ai/llamafile/releases): Apache 2.0, giới hạn 4 GB, bản 0.10.7 (xem ngày 01/01/2027).
- [llamafile – Quickstart](https://docs.mozilla.ai/llamafile/getting-started/quickstart) và [Security](https://docs.mozilla.ai/llamafile/reference/security): file mẫu 1,77 GB, lớp rào không có trên Windows (xem ngày 01/01/2027).
- [LocalAI – Download](https://localai.io/download/) và [cài trên Windows](https://localai.io/docs/start/install/windows/): app thử nghiệm, phần có trên Windows (xem ngày 01/01/2027).
- [LocalAI – Quickstart](https://localai.io/docs/start/quickstart/) và [Desktop app](https://localai.io/docs/start/install/desktop/): cổng 8080, chưa đòi đăng nhập, app chỉ mở trong máy (xem ngày 01/01/2027).
- [LocalAI – GitHub](https://github.com/mudler/LocalAI) và [các bản phát hành](https://github.com/mudler/LocalAI/releases): MIT, bản 5.3.1 (xem ngày 01/01/2027).
