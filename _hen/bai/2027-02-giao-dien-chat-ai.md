---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Giao diện chat AI tự cài cho nhóm nhỏ: so 8 bản và giấy phép
duong_dan: giao-dien-chat-ai
tu_khoa: giao diện chat AI
mo_ta: So 8 giao diện chat AI tự cài cho nhóm nhỏ: bản nào có tài khoản từng người, giấy phép cho đổi logo hay không, máy cần gì, có tiếng Việt chưa.
sapo: LibreChat là giao diện chat AI hợp với nhóm muốn giấy phép MIT, mỗi người một tài khoản. Open WebUI có tiếng Việt đầy đủ hơn, nhóm tới 50 người được đổi logo. NextChat và big-AGI không có tài khoản riêng.
ngay_dang: 2027-02-06
dang_luc: 2027-02-06T12:00+07:00
anh_alt: Ảnh bìa bài so 8 giao diện chat AI tự cài cho nhóm nhỏ
---
## Giao diện chat AI tự cài: bảng so 8 bản

Cả tám bản đều là phần vỏ: khung chat, lịch sử, tài khoản. Phần trả lời đến từ mô hình bạn nối vào, trả tiền theo lượt cho hãng AI hoặc chạy trên máy mình. Chưa muốn cài gì thì xem [bài so chatbot AI tiếng Việt miễn phí](/cong-nghe-ai/chatbot-ai-tieng-viet-mien-phi/).

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Giấy phép phần mềm | Tài khoản từng người | Máy chủ hãng ghi | Vướng ở đâu | Tiếng Việt |
|---|---|---|---|---|---|
| [AnythingLLM](https://anythingllm.com) | MIT | Có, ở bản Docker | RAM 2 GB, CPU 2 nhân có AVX2 | Bản cài máy bàn chỉ cho một người | Có |
| [Hugging Face Chat UI](https://github.com/huggingface/chat-ui) | Apache-2.0 | Có, qua dịch vụ đăng nhập ngoài | Chưa thấy hãng ghi | Phải tự nối đăng nhập OpenID | Chưa thấy hãng ghi |
| [LibreChat](https://www.librechat.ai) | MIT | Có | RAM 1 GB, nên có 2 GB | Cài kéo theo nhiều dịch vụ | Có, mới dịch phần nhỏ |
| [Onyx](https://github.com/onyx-dot-app/onyx) | MIT, trừ các thư mục "ee" | Có | Lite 2 GB RAM, Standard 10 GB | Phân quyền theo vai trò thuộc bản Enterprise | Không có trong 9 thứ tiếng |
| [LobeHub (tên cũ LobeChat)](https://github.com/lobehub/lobehub) | LobeHub Community License | Có | RAM 4 GB, CPU 2 nhân | Sửa rồi phân phối phải mua giấy phép | Có |
| [Open WebUI](https://github.com/open-webui/open-webui) | Open WebUI License | Có | Chưa thấy mức tối thiểu | Quá 50 người thì cấm đổi logo | Có |
| [big-AGI](https://big-agi.com) | MIT | Không | Máy chạy được Docker hoặc Node | Ai vào được đều tiêu được tiền API | Chưa thấy hãng ghi |
| [NextChat](https://github.com/ChatGPTNextWeb/NextChat) | MIT | Không, chung mật khẩu | Node 18 hoặc Docker 20 | Bản phát hành cuối từ tháng 7/2025 | Có |

Mã của cả tám bản tải về không mất tiền. Khoản phải trả là máy chủ và tiền gọi mô hình.

## Xếp theo tiêu chí nào

Bảng chia theo hai điều: mỗi người có một tài khoản hay không, và giấy phép có trói tay không. Bốn dòng đầu có tài khoản riêng và phần lõi theo giấy phép mã mở quen thuộc. Hai dòng giữa, LobeHub và Open WebUI, cũng có tài khoản nhưng dùng giấy phép do hãng tự viết, nên không phải mã nguồn mở đúng nghĩa. Hai dòng cuối không có tài khoản. Trong từng nhóm xếp theo chữ cái, không phân hơn kém.

Ngày xem: 01/01/2027. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món, cũng chưa cài bản nào lên máy chủ.

## Từng bản: cài ra sao, kẹt chỗ nào

### AnythingLLM

**Hợp với:** nhóm muốn hỏi đáp trên tài liệu nội bộ.

Hãng làm hai bản khác nhau. Bản cài cho Windows, Mac, Linux dành cho một người. Muốn có quản trị viên, người quản lý và người dùng thường thì phải chạy Docker, bật chế độ nhiều người, và bật rồi thì không quay lại chế độ một người được. Bản Docker còn cho thay màu, thay thương hiệu, mà giấy phép vẫn là MIT. Máy Intel đời trước 2013 dễ vướng: CPU thiếu AVX2 thì bản cài mặc định tự thoát. Bản 1.21.0 ra ngày 11/12/2026.

### Hugging Face Chat UI

**Hợp với:** nhóm có lập trình viên, thích khung chat gọn.

Đây là mã đang chạy trang HuggingChat. Nó chỉ nói chuyện với dịch vụ theo chuẩn API của OpenAI, như Ollama, llama.cpp hay OpenRouter. Lịch sử chat nằm trong MongoDB. Tài khoản phải mượn từ một dịch vụ đăng nhập OpenID, chẳng hạn Google, rồi khai danh sách email được vào. Apache-2.0 cho sửa và bán lại, miễn giữ thông báo bản quyền. Bản đánh số mới nhất là 0.10.0, ngày 11/05/2026, còn mã thì tháng 12/2026 vẫn có người sửa. Không rành dòng lệnh thì đừng bắt đầu từ đây.

### LibreChat

**Hợp với:** nhóm dùng nhiều hãng AI, muốn đổi logo.

Giấy phép MIT không có điều khoản nào về logo. Người dùng đăng nhập bằng email, tài khoản mạng xã hội hoặc hệ thống của công ty, có trang quản trị trên trình duyệt. Đổi lại, bộ cài Docker mặc định dựng cùng lúc ứng dụng, trang quản trị, MongoDB, Meilisearch, phần đọc tài liệu và PostgreSQL. Chính hãng cũng viết Open WebUI hợp hơn nếu bạn cần cài ngắn nhất. README có ghi tiếng Việt, nhưng tệp dịch hôm xem có 348 dòng, tệp tiếng Anh có 7.008 dòng. Ai không đọc được tiếng Anh sẽ khó dùng. Trang chủ báo LibreChat đang về với ClickHouse. Bản 0.9.0 ra ngày 29/12/2026, còn rất mới.

### Onyx

**Hợp với:** công ty cần tìm trong kho tài liệu chung.

Bản Lite chỉ là khung chat, hãng ghi tối thiểu 2 nhân và 2 GB RAM, nhưng không lập chỉ mục tài liệu. Muốn nối và tìm trong các kho của công ty thì lên bản Standard: 4 nhân, 10 GB RAM, 32 GB đĩa cộng thêm khoảng 2,5 lần dữ liệu. Bản Community là MIT; mã trong các thư mục "ee" theo giấy phép Enterprise, giá phải hỏi. Giao diện có chín thứ tiếng, không có tiếng Việt. Tháng 10/2026 Onyx báo về với Zoom và nói sản phẩm không đổi. Bản 6.0.4 ra ngày 29/12/2026. Tiệm vài người không cần tới mức này.

### LobeHub (tên cũ LobeChat)

**Hợp với:** nhóm dùng nguyên bản, không định sửa mã.

Giấy phép dựa trên Apache-2.0 rồi thêm điều kiện. Chạy trong công ty hay đem phục vụ khách đều được khi giữ nguyên mã. Viết lại thành sản phẩm khác rồi phân phối thì phải xin giấy phép thương mại. Sửa mã chỉ để dùng trong nhà thì văn bản không nêu riêng, nên hỏi hãng cho chắc. Mục dành cho người góp mã còn ghi hãng được siết hoặc nới giấy phép về sau. Trên Windows phải chạy qua WSL 2. Bản 2.3.12 ra ngày 26/12/2026. Nhóm làm phần mềm bán lại cho khách nên tránh.

### Open WebUI

**Hợp với:** nhóm tới 50 người, cần menu tiếng Việt.

Cài được bằng một container, bằng pip, hoặc bằng ứng dụng cho Windows, Mac, Linux; chạy lâu dài thì hãng khuyên Linux. Tệp tiếng Việt hôm xem có 6.119 dòng, không dòng nào bỏ trống. Về giấy phép: từ 50 người trở xuống trong 30 ngày bất kỳ thì được thay tên và logo. Đông hơn vẫn dùng miễn phí, kể cả để kinh doanh, nhưng phải để nguyên chữ Open WebUI. Muốn bỏ thì mua giấy phép doanh nghiệp hoặc xin phép bằng văn bản; trang giải thích dành lối xin phép này cho người góp mã đáng kể. Bản 0.14.3 ra ngày 18/12/2026. Hãng đo bản gọn "slim" lúc nghỉ dùng khoảng 300 MiB RAM, đó chưa phải mức khuyên dùng.

### big-AGI

**Hợp với:** một người rành AI, hỏi nhiều mô hình.

Bản tự cài không có màn hình đăng nhập. Lịch sử, cài đặt và khóa API của ai nằm trong trình duyệt của người đó; xóa dữ liệu trình duyệt là mất. Hãng cảnh báo thẳng: đặt khóa API trên máy chủ thì người nào mở được địa chỉ cũng tiêu được khóa đó, nên phải tự dựng một lớp mật khẩu phía trước. Đồng bộ nhiều máy chỉ có ở gói Pro trên big-agi.com, 10,99 USD nếu trả từng tháng. Giấy phép MIT, bản 2.2.0 ngày 23/12/2026. Nhóm cần quản trị viên thì chọn bản khác.

### NextChat

**Hợp với:** hai ba người tin nhau, cần khung chat nhẹ.

Dữ liệu cũng nằm trong trình duyệt. Cả nhóm vào bằng mật khẩu chung khai trong biến CODE, có thể đặt nhiều mật khẩu, nhưng không có chuyện ai thấy gì, ai dùng bao nhiêu. Phân quyền và kho kiến thức nằm ở bản Enterprise, phải viết thư hỏi. README có tiếng Việt trong danh sách ngôn ngữ. Kho mã còn được sửa ngày 30/12/2026, song bản đóng gói 2.16.1 đã ra từ 29/07/2025. Ai chỉ tải bản đóng gói sẽ thiếu các chỗ vá sau ngày đó.

## Khung chat một giấy phép, mô hình một giấy phép

Giấy phép trong bảng chỉ nói về khung chat. Mô hình nối vào có luật riêng. Gọi API của một hãng thì theo điều khoản của hãng đó. Tải mô hình về chạy thì đọc mục License trên trang của đúng mô hình ấy, vì có mô hình cấm dùng để kinh doanh. Khung chat MIT không gỡ được lệnh cấm đó. Chọn mô hình thì xem [bài mô hình AI mã nguồn mở cho laptop RAM 16 GB](/cong-nghe-ai/mo-hinh-ai-ma-nguon-mo/), chọn chương trình chạy thì xem [bài chạy AI local trên máy tính](/cong-nghe-ai/chay-ai-local/).

## Có gửi dữ liệu ra ngoài không

Tự cài thì lịch sử chat nằm chỗ bạn. Còn câu hỏi vẫn đi tới hãng AI nếu bạn nối API của họ. Phần do chính chương trình gửi đi, tài liệu và mã nguồn của hãng cho thấy:

- AnythingLLM gửi thống kê ẩn danh, không kèm nội dung chat. Tắt ở mục Privacy hoặc đặt DISABLE_TELEMETRY là "true".
- Onyx gửi số liệu về mức dùng và tình trạng máy, không kèm câu hỏi hay tài liệu. Cũng tắt bằng DISABLE_TELEMETRY.
- Open WebUI hỏi GitHub xem có bản mới và tải mô hình phụ từ Hugging Face. Đặt OFFLINE_MODE là True thì cả hai ngừng.
- big-AGI tự cài không gửi thống kê, nhưng trình duyệt có tải mục "What's New" từ big-agi.com.
- NextChat gắn sẵn Google Analytics: không điền GA_ID thì mã nguồn dùng mã mặc định của dự án. README không nhắc chuyện này.
- LobeHub, LibreChat và Chat UI chỉ bật công cụ đo lượt xem khi bạn tự điền mã.

## Chọn nhanh theo nhu cầu

- Nhóm tới 50 người, nhiều người không đọc tiếng Anh: Open WebUI.
- Muốn gắn tên công ty mình, không lo số người: LibreChat hoặc AnythingLLM bản Docker.
- Hỏi đáp trên hợp đồng, quy trình nội bộ: AnythingLLM trước, Onyx Standard khi kho tài liệu lớn.
- Chỉ có máy Windows, không biết Docker: thử ứng dụng máy bàn của Open WebUI hoặc AnythingLLM cho một người trước đã.
- Một người dùng, thích so câu trả lời: big-AGI.

## Liên quan gì tới bạn

Tính cho một văn phòng năm người: một máy để bàn RAM 8 GB bật suốt giờ làm là vừa chạm mức tối thiểu của Docker Desktop trên Windows. Phần mềm này miễn phí cho công ty dưới 250 người và doanh thu dưới 10 triệu USD một năm. Mô hình cứ gọi qua API, đừng bắt máy đó chạy luôn mô hình.

Tuần đầu chỉ mở trong mạng Wi-Fi văn phòng. Làm xong bốn việc này hãy tính chuyện cho nhân viên vào từ nhà:

1. Xem ai đăng ký được. LibreChat để sẵn ALLOW_REGISTRATION là true, ai có địa chỉ cũng tự tạo được tài khoản. Open WebUI thì khóa đăng ký sau người đầu tiên, và người đó thành quản trị viên, nên cài xong phải tự tạo tài khoản ngay.
2. Đừng mở thẳng cổng ra Internet. Open WebUI mặc định nhận kết nối từ mọi đường mạng vào máy; hãng khuyên đặt sau một lớp trung gian có HTTPS.
3. Đặt mức chi tối đa mỗi tháng ở trang của hãng bán API. Lộ khóa thì mất tới mức đó là dừng.
4. Chép dữ liệu ra ổ khác mỗi tuần, kèm tệp cấu hình chứa khóa. LibreChat mã hóa khóa API trong cơ sở dữ liệu bằng CREDS_KEY; mất khóa này thì mọi người phải nhập lại.

Có người nghỉ việc thì khóa tài khoản ngay hôm đó. NextChat và big-AGI không có tài khoản để khóa, bạn phải đổi mật khẩu chung rồi báo lại cả nhóm.

## Nguồn

- [Open WebUI – LICENSE](https://github.com/open-webui/open-webui/blob/HEAD/LICENSE): điều khoản tên, logo và mốc 50 người trong 30 ngày (xem ngày 01/01/2027).
- [Open WebUI – Giải thích giấy phép](https://docs.openwebui.com/license/): dùng để kinh doanh, các trường hợp được đổi logo (xem ngày 01/01/2027).
- [Open WebUI – Quick Start](https://docs.openwebui.com/getting-started/quick-start/): cách cài, hệ điều hành, RAM bản slim (xem ngày 01/01/2027).
- [Open WebUI – FAQ](https://docs.openwebui.com/faq/): dữ liệu lưu ở đâu, hai loại kết nối ra ngoài.
- [Open WebUI – Hardening](https://docs.openwebui.com/getting-started/advanced-topics/hardening): đăng ký tự khóa, cổng mạng, HTTPS.
- [Open WebUI – Users & Access](https://docs.openwebui.com/features/authentication-access/): tài khoản, vai trò, nhóm.
- [Open WebUI – Tệp tiếng Việt](https://github.com/open-webui/open-webui/blob/HEAD/src/lib/i18n/locales/vi-VN/translation.json): số dòng đã dịch.
- [Open WebUI – Releases](https://github.com/open-webui/open-webui/releases): bản 0.14.3.
- [LibreChat – LICENSE](https://github.com/LibreChat-AI/LibreChat/blob/HEAD/LICENSE): MIT.
- [LibreChat – Kho mã](https://github.com/LibreChat-AI/LibreChat): cách đăng nhập, trang quản trị, danh sách ngôn ngữ.
- [LibreChat – So với Open WebUI](https://www.librechat.ai/docs/compare/librechat_vs_open_webui): các dịch vụ dựng kèm, khi nào nên chọn bên kia.
- [LibreChat – Remote Hosting](https://www.librechat.ai/docs/remote): RAM tối thiểu và mức nên có (xem ngày 01/01/2027).
- [LibreChat – Trang chủ](https://www.librechat.ai): thông báo về với ClickHouse.
- [LibreChat – Biến môi trường](https://www.librechat.ai/docs/configuration/dotenv): CREDS_KEY mã hóa khóa API đã lưu.
- [LibreChat – Tệp cấu hình mẫu](https://github.com/LibreChat-AI/LibreChat/blob/HEAD/.env.example): mã Google Tag Manager để trống.
- [LibreChat – Authentication](https://www.librechat.ai/docs/configuration/authentication): ALLOW_REGISTRATION để sẵn là true.
- [LibreChat – Tệp tiếng Việt](https://github.com/LibreChat-AI/LibreChat/blob/HEAD/client/src/locales/vi/translation.json) và [tệp tiếng Anh](https://github.com/LibreChat-AI/LibreChat/blob/HEAD/client/src/locales/en/translation.json): số dòng của mỗi tệp.
- [LibreChat – Releases](https://github.com/LibreChat-AI/LibreChat/releases): bản 0.9.0.
- [AnythingLLM – LICENSE](https://github.com/Mintplex-Labs/anything-llm/blob/HEAD/LICENSE): MIT.
- [AnythingLLM – Kho mã](https://github.com/Mintplex-Labs/anything-llm): phần chỉ có ở Docker, thống kê ẩn danh và cách tắt.
- [AnythingLLM – System Requirements](https://docs.anythingllm.com/installation-docker/system-requirements): RAM, CPU, AVX2 (xem ngày 01/01/2027).
- [AnythingLLM – Security and Access](https://docs.anythingllm.com/features/security-and-access): vai trò, bật nhiều người thì không quay lại được.
- [AnythingLLM – Desktop hay Docker](https://docs.anythingllm.com/installation-desktop/overview): bảng khác nhau giữa hai bản.
- [AnythingLLM – Tệp tiếng Việt](https://github.com/Mintplex-Labs/anything-llm/blob/HEAD/frontend/src/locales/vn/common.js): giao diện tiếng Việt.
- [AnythingLLM – Releases](https://github.com/Mintplex-Labs/anything-llm/releases): bản 1.21.0.
- [LobeHub – LICENSE](https://github.com/lobehub/lobehub/blob/HEAD/LICENSE): điều kiện kinh doanh và sửa mã.
- [LobeHub – Hướng dẫn Docker Compose](https://github.com/lobehub/lobehub/blob/HEAD/docs/self-hosting/platform/docker-compose.mdx): cấu hình tối thiểu, WSL 2 (xem ngày 01/01/2027).
- [LobeHub – Đăng nhập](https://github.com/lobehub/lobehub/blob/HEAD/docs/self-hosting/auth.mdx): email, mật khẩu, giới hạn email được vào.
- [LobeHub – Biến thống kê](https://github.com/lobehub/lobehub/blob/HEAD/docs/self-hosting/environment-variables/analytics.mdx): chỉ chạy khi điền mã.
- [LobeHub – Thư mục tiếng Việt](https://github.com/lobehub/lobehub/tree/HEAD/locales/vi-VN): giao diện tiếng Việt.
- [LobeHub – Bản 2.3.12](https://github.com/lobehub/lobehub/releases/tag/v2.3.12): số bản và ngày ra.
- [Onyx – LICENSE](https://github.com/onyx-dot-app/onyx/blob/HEAD/LICENSE): phần MIT và các thư mục "ee".
- [Onyx – Resourcing](https://docs.onyx.app/deployment/getting_started/resourcing): cấu hình Lite và Standard (xem ngày 01/01/2027).
- [Onyx – Pricing](https://onyx.app/pricing): phân quyền theo vai trò thuộc Enterprise, giá phải hỏi (xem ngày 01/01/2027).
- [Onyx – Thư mục ngôn ngữ](https://github.com/onyx-dot-app/onyx/tree/main/web/src/i18n/messages): chín thứ tiếng, không có tiếng Việt.
- [Onyx – Release Notes](https://docs.onyx.app/changelog): thống kê gửi đi và cách tắt.
- [Onyx – Blog](https://onyx.app/blog): thông báo về với Zoom.
- [Onyx – Bản 6.0.4](https://github.com/onyx-dot-app/onyx/releases/tag/v6.0.4): số bản và ngày ra.
- [Chat UI – LICENSE](https://github.com/huggingface/chat-ui/blob/HEAD/LICENSE): Apache-2.0.
- [Chat UI – Kho mã](https://github.com/huggingface/chat-ui): chỉ nhận API chuẩn OpenAI, MongoDB.
- [Chat UI – Tệp cấu hình mẫu](https://github.com/huggingface/chat-ui/blob/HEAD/.env): đăng nhập OpenID, danh sách email được vào, mã đo lượt xem để trống.
- [Chat UI – Releases](https://github.com/huggingface/chat-ui/releases): bản 0.10.0.
- [big-AGI – LICENSE](https://github.com/enricoros/big-AGI/blob/HEAD/LICENSE): MIT.
- [big-AGI – Run it yourself](https://big-agi.com/docs/self-host): không có đăng nhập, lưu trong trình duyệt, máy cần gì (xem ngày 01/01/2027).
- [big-AGI – Keys and access control](https://big-agi.com/docs/self-host-configuration): cảnh báo về khóa API trên máy chủ.
- [big-AGI – What leaves your browser](https://big-agi.com/docs/privacy-data-flow): bản tự cài không gửi thống kê.
- [big-AGI – Kho mã](https://github.com/enricoros/big-AGI): giá gói Pro, bản 2.2.0 (xem ngày 01/01/2027).
- [NextChat – LICENSE](https://github.com/ChatGPTNextWeb/NextChat/blob/HEAD/LICENSE): MIT.
- [NextChat – Kho mã](https://github.com/ChatGPTNextWeb/NextChat): mật khẩu chung, lưu trong trình duyệt, ngôn ngữ, bản Node và Docker cần có.
- [NextChat – Mã cấu hình máy chủ](https://github.com/ChatGPTNextWeb/NextChat/blob/HEAD/app/config/server.ts) và [mã trang chính](https://github.com/ChatGPTNextWeb/NextChat/blob/HEAD/app/layout.tsx): Google Analytics gắn sẵn.
- [NextChat – Releases](https://github.com/ChatGPTNextWeb/NextChat/releases): bản 2.16.1.
- [Docker – Cài Docker Desktop trên Windows](https://docs.docker.com/desktop/setup/install/windows-install/): RAM 8 GB (xem ngày 01/01/2027).
- [Docker – Giấy phép Docker Desktop](https://docs.docker.com/subscription/desktop-license/): mốc 250 người, 10 triệu USD (xem ngày 01/01/2027).
