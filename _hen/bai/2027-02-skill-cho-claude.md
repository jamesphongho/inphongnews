---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Skill cho Claude: 8 món chính thức cho việc giấy tờ
duong_dan: skill-cho-claude
tu_khoa: skill cho Claude
mo_ta: 8 skill cho Claude lấy từ kho chính thức của Anthropic: món nào làm Word, Excel, slide, PDF, chạy mã gì, giấy phép nào, sửa lần cuối khi nào, vướng ở đâu.
sapo: Skill cho Claude làm Word, Excel, PowerPoint, PDF có sẵn trong ứng dụng, kể cả gói miễn phí. Bốn món còn lại lo thư nội bộ, áp phích, bộ màu và tự viết skill. Bật skill là cho chạy mã trên tệp của bạn.
ngay_dang: 2027-02-04
dang_luc: 2027-02-04T12:00+07:00
anh_alt: Ảnh bìa bài skill cho Claude làm giấy tờ văn phòng
---
## 8 skill cho Claude trong kho chính thức

Skill là một thư mục hướng dẫn, có khi kèm mã, để Claude mở ra đọc lúc gặp đúng loại việc. Tám món này đều nằm trong kho `anthropics/skills` trên GitHub, do chính Anthropic giữ.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Làm được gì | Chạy mã gì | Giấy phép | Sửa lần cuối | Vướng ở đâu |
|---|---|---|---|---|---|
| [docx](https://github.com/anthropics/skills/tree/main/skills/docx) | Tạo, đọc, sửa Word; ghi chú, theo dõi sửa đổi | JavaScript, Python, LibreOffice | Apache 2.0 | 16/11/2026 | Tệp .doc đời cũ phải đổi sang .docx |
| [xlsx](https://github.com/anthropics/skills/tree/main/skills/xlsx) | Tạo, sửa Excel, CSV; viết và tính lại công thức | Python, LibreOffice | Apache 2.0 | 16/11/2026 | Lưu tệp có sẵn làm rơi hộp chữ, hình vẽ |
| [pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) | Tạo, sửa slide; đọc ghi chú người nói | JavaScript, Python, LibreOffice | Apache 2.0 | 16/11/2026 | Không tô chuyển màu được, phải chèn ảnh thay |
| [pdf](https://github.com/anthropics/skills/tree/main/skills/pdf) | Ghép, tách, điền mẫu, đặt mật khẩu, đọc bản scan | Python, JavaScript, qpdf | Apache 2.0 | 14/11/2026 | Chưa thấy trang nào ghi riêng tiếng Việt |
| [internal-comms](https://github.com/anthropics/skills/tree/main/skills/internal-comms) | Viết báo cáo tuần, thư nội bộ, hỏi đáp | Không kèm mã | Apache 2.0 | 20/04/2026 | Mẫu tiếng Anh, viết cho công ty lớn |
| [theme-factory](https://github.com/anthropics/skills/tree/main/skills/theme-factory) | Phủ 1 trong 10 bộ màu, font lên tài liệu | Không kèm mã | Apache 2.0 | 20/04/2026 | Chỉ đổi màu và font, không sửa nội dung |
| [canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | Vẽ áp phích, xuất PDF hoặc PNG | Claude tự viết mã lúc làm | Apache 2.0 | 20/04/2026 | Cố ý để rất ít chữ, mặc định một trang |
| [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | Hỏi bạn rồi viết, chạy thử skill mới | Python, gọi lại chính Claude | Apache 2.0 | 20/04/2026 | Chạy thử nhiều lượt, tốn hạn mức |

## Xếp theo tiêu chí nào

Bốn món theo loại tệp đứng trước, vì giấy tờ nào rồi cũng ra Word, Excel, slide hoặc PDF, mà chúng lại có sẵn. Kế đó là thư từ, trình bày, áp phích. Món để tự viết skill đứng cuối, lúc nào việc lặp lại nhiều mới cần. Đây là thứ tự theo nhu cầu, không xếp hạng hơn kém.

Mỗi món được xem bốn điều: trang hướng dẫn gốc, mã kèm theo, tệp giấy phép trong đúng thư mục đó và lần sửa cuối. Ngày xem là 01/01/2027. Ở bốn món sau, lần 20/04/2026 chỉ điền tên chủ bản quyền vào tệp giấy phép. Trước đó skill-creator sửa ngày 06/03/2026, ba món kia đứng yên từ 01/12/2025. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món.

Kho còn nhiều skill nữa. Bài bỏ doc-coauthoring vì thư mục không có tệp giấy phép, bỏ brand-guidelines vì nó chỉ áp màu và font của riêng Anthropic.

## Gói nào dùng được, giấy phép cho phép gì

Trung tâm trợ giúp ghi skill mở cho Free, Pro, Max, Ultra, Team và Enterprise, miễn là mục chạy mã đang bật. Bốn skill Word, Excel, PowerPoint, PDF có sẵn cho mọi người, Claude tự gọi khi cần.

Bốn món còn lại thì các trang của Anthropic đang ghi lệch nhau. Trang trợ giúp nói gói Free cũng bật được skill mẫu và tải skill riêng lên. Trang giới thiệu của kho lại nói skill mẫu có sẵn cho gói trả tiền, tài liệu cho lập trình viên thì ghi tải skill riêng chỉ có từ Pro trở lên. Dùng gói Free thì mở danh sách skill trong tài khoản ra xem, thấy món nào là có món đó.

Về giấy phép, nhiều nơi còn chép lại rằng docx, xlsx, pptx, pdf đi theo điều khoản riêng. Điều đó đúng tới đầu tháng 11/2026. Ngày 06/11/2026 Anthropic chuyển cả bốn sang Apache 2.0, và tám tệp giấy phép hiện đều là bản này: được chép, sửa, dùng cho việc kinh doanh, khi phát lại phải giữ tệp giấy phép và ghi chỗ đã đổi. Đi kèm là câu giao nguyên trạng, không bảo hành. Trang kho cũng dặn đây là bản để minh họa và học, kết quả trên ứng dụng có thể khác, nên kiểm kỹ trước việc quan trọng.

## Cái mất khi bật skill

Bật skill tức là cho Claude chạy mã trên tệp bạn đưa. Chạy ở đâu thì rủi ro khác nhau:

- Trên web và ứng dụng Claude, mã chạy trong một máy ảo riêng, mỗi tệp tối đa 30 MB. Gói cá nhân và Team mặc định cho máy ảo đó ra mạng để lấy thư viện. Trang trợ giúp ghi rủi ro này: câu lệnh giấu trong tệp có thể dụ Claude gửi dữ liệu ra ngoài. Tệp kín thì tắt "Allow network egress" trong Settings > Capabilities; dịch vụ đã nối với Claude vẫn là một đường ra khác, phải ngắt riêng.
- Trong Claude Code, mã chạy thẳng trên máy bạn, với đường ra mạng y như mọi chương trình khác. Bốn skill văn phòng ở đây không có sẵn, phải cài qua plugin.

Tài liệu cho lập trình viên ghi thêm: nội dung skill và dữ liệu lúc chạy được lưu theo chính sách lưu giữ chung, khách có thỏa thuận không lưu dữ liệu cũng không được miễn. Với gói cá nhân, mục cho dùng chat để huấn luyện ở trang giá ghi "Opt-out", nghĩa là bạn phải tự tắt.

## Từng skill có gì cần biết thêm

### docx

**Hợp với:** người soạn hợp đồng, công văn, báo cáo Word.

Nó mở tệp Word ra thành các mảnh, sửa từng mảnh rồi gói lại thành tệp mới, sau đó đổi sang ảnh để Claude tự nhìn lại trang. Nhờ sửa kiểu theo dõi sửa đổi thì có bước dò chỗ nào đổi mà quên đánh dấu. Khổ giấy mặc định là A4, hợp với máy in ở mình. Khi chấp nhận hết dấu sửa để ra bản sạch, một đoạn đã xóa có thể để lại dấu đầu dòng trống. Hướng dẫn cũng coi tài liệu từ người ngoài là thứ chưa tin được. Ai soạn trên Google Docs thì đừng chọn món này, nó ghi rõ không làm phần đó.

### xlsx

**Hợp với:** người làm bảng kê, sổ thu chi.

Skill viết công thức sống, nhờ LibreOffice tính lại rồi dò ô lỗi. Hướng dẫn ghi tính không báo lỗi chỉ chứng tỏ công thức chạy, chưa chắc đúng, nên vẫn phải dò vài dòng bằng tay. Tệp có nút bấm macro đuôi .xlsm sẽ mất macro nếu Claude quên một tùy chọn lúc mở. Mở nhầm kiểu chỉ lấy giá trị rồi lưu lại thì mọi công thức thành số cố định, không quay lại được. Nó còn né các hàm mới như XLOOKUP, FILTER. Luôn giữ tệp gốc ở chỗ khác.

### pptx

**Hợp với:** người sửa slide từ mẫu sẵn của cơ quan.

Claude chụp cả bộ slide thành lưới ảnh nhỏ để xem bố cục, rồi nhân bản trang mẫu, thay chữ, thay hình. Đọc được cả bảng, số liệu trong biểu đồ và chữ mô tả ảnh. Hướng dẫn dành nguyên một khúc dài kể các kiểu viết sai làm PowerPoint báo tệp hỏng, và bắt Claude chạy bước soát trước khi giao. Bước soát đó xem bằng LibreOffice, font nào thiếu thì bị thay, nên nhận tệp về phải mở bằng PowerPoint rồi lật từng trang. Chỉ cần năm slide toàn chữ thì gõ tay còn lẹ hơn.

### pdf

**Hợp với:** người hay ghép hồ sơ, điền biểu mẫu.

Điền được cả mẫu có ô sẵn lẫn mẫu chỉ là hình: loại sau Claude dò hoặc ước chừng tọa độ rồi chèn chữ đè lên, nên soi kỹ từng ô. Gỡ mật khẩu chỉ làm được khi bạn đưa mật khẩu. Bản scan thì đọc bằng nhận dạng chữ, ví dụ trong hướng dẫn không nhắc tới gói tiếng Việt, coi chừng rơi dấu ở tên người, địa chỉ. Số mũ, chỉ số nhỏ như m² gõ thẳng vào PDF mới tạo có thể ra ô đen. Ký số thì trang này không nói tới.

### internal-comms

**Hợp với:** người viết báo cáo tuần, thư cho cả công ty.

Cả skill chỉ là một trang hướng dẫn và bốn tệp mẫu: cập nhật ba phần (tiến độ, kế hoạch, vướng mắc), bản thư công ty, hỏi đáp, thư chung. Điều cần để ý nằm trong mẫu thư công ty: nó dặn Claude lục Slack, hộp thư, lịch, tài liệu nếu bạn đã nối những nơi đó. Nhờ viết một lá thư mà nó đọc lan sang hộp thư là vậy. Mẫu này viết cho chỗ hơn 1.000 người, tiệm năm người dùng sẽ thấy rườm rà.

### theme-factory

**Hợp với:** người cần slide, trang giới thiệu đồng bộ màu.

Mười bộ màu dựng sẵn, mỗi bộ có mã màu và cặp font cho tiêu đề, thân bài, kèm một tệp PDF để xem trước. Claude phải hỏi bạn chọn bộ nào rồi mới phủ, không ưng thì đặt bộ mới theo lời tả. Trang không nói font nào đủ dấu tiếng Việt, nên thử câu có "ữ, ặ, ỗ" trước khi phủ cả tài liệu. Công ty đã có bộ nhận diện riêng thì không cần tới món này.

### canvas-design

**Hợp với:** người cần một tấm áp phích ít chữ.

Claude viết trước một trang ý tưởng thẩm mỹ rồi vẽ theo, mặc định gói trong một trang, muốn nhiều hơn phải nói. Hướng dẫn bắt chữ càng ít càng tốt, thành ra thông báo nghỉ lễ hay bảng giá không hợp. Nó còn dặn Claude làm sao cho giống đồ người thật bỏ vô số giờ ra vẽ; giao cho khách thì bạn phải tự nói là hình máy làm. Thư mục có sẵn nhiều bộ font dùng giấy phép mở, đồng thời cho phép tải thêm font bất kỳ từ mạng, lúc đó bạn tự xem font ấy có được dùng để bán hàng không. Chưa thấy trang nào ghi font kèm theo có đủ dấu tiếng Việt.

### skill-creator

**Hợp với:** người có một việc giấy tờ lặp mỗi tuần.

Nó phỏng vấn bạn, viết bản nháp, rồi chạy hai ba câu thử, so lúc có skill với lúc không. Trong Claude Code, mỗi câu thử mở hai trợ lý phụ, mã của nó còn gọi lại Claude bằng chính tài khoản đang đăng nhập, hạn mức vơi nhanh. Trang xem kết quả chạy ở cổng 3117 trên máy, và trên Mac, Linux mã sẽ tắt chương trình nào đang chiếm cổng đó. Trên web thì không có trợ lý phụ, phần so sánh bị cắt bớt. Việc chỉ làm một lần thì dặn thẳng trong chat là đủ.

## Bật, tắt và gỡ

1. Vào Settings, mục Capabilities, bật "Code execution and file creation", giao diện mới ghi là "Create and edit files". Gói cá nhân thường đã bật sẵn.
2. Bốn skill văn phòng tự chạy khi bạn đưa tệp hoặc nhờ tạo tệp.
3. Món khác: mở phần Skills, gạt công tắc ở món cần. Tắt thì gạt lại.
4. Skill tự tải lên: gạt tắt, bấm dấu ba chấm, chọn Delete. Dùng Claude Code thì gỡ plugin đã cài.

Chỉ lấy skill từ nơi tin được, và đọc tệp `SKILL.md` trước khi tải lên. Tài liệu của hãng dặn coi việc này như cài phần mềm.

## Chọn nhanh theo nhu cầu

- Sửa hợp đồng mà vẫn thấy chỗ đã sửa: docx.
- Cộng bảng kê, dò công thức sai: xlsx, trên bản sao.
- Ghép giấy tờ thành một tệp nộp: pdf.
- Thay số liệu vào bộ slide cũ: pptx.
- Báo cáo tuần cho sếp: internal-comms, dịch mẫu sang tiếng Việt trước.
- Tuần nào cũng làm cùng một biểu mẫu: skill-creator, sau khi đã làm tay vài lần cho rõ các bước.

## Liên quan gì tới bạn

Giấy tờ ở Việt Nam có vài thứ mẫu nước ngoài không tính tới: quốc hiệu, tiêu ngữ, font Times New Roman, số tiền viết bằng chữ. Claude không tự biết cơ quan bạn đòi lề bao nhiêu. Đưa nó một tệp mẫu đã được nhận, dặn "giữ nguyên định dạng, chỉ thay phần trong ngoặc", sẽ ít sai hơn là tả bằng lời.

Bảng kê tải từ cơ quan có khi kèm macro hoặc hộp chữ hướng dẫn. Mở bản lưu của Claude lên, so với tệp gốc, thiếu nút thì chép số sang tệp gốc rồi nộp tệp gốc.

Ảnh căn cước, bảng lương, hồ sơ bệnh thì đừng thả lên. Thay tên bằng chữ A, B, đổi số thật thành số giả, làm xong mẫu rồi tự điền lại trên máy mình.

## Nguồn

- [Anthropic – Kho anthropics/skills](https://github.com/anthropics/skills): danh sách skill, câu để minh họa và học, câu có sẵn cho gói trả tiền (xem ngày 01/01/2027).
- [Anthropic – Lần đổi giấy phép bốn skill văn phòng](https://github.com/anthropics/skills/commits/main/skills/docx): chuyển sang Apache 2.0 ngày 06/11/2026, số #2146, lần sửa 16/11/2026 (xem ngày 01/01/2027).
- [Anthropic – Lần điền tên chủ bản quyền](https://github.com/anthropics/skills/pull/990): lần sửa 20/04/2026 đổi gì.
- [Anthropic – Giấy phép của docx](https://github.com/anthropics/skills/blob/main/skills/docx/LICENSE.txt): bản Apache 2.0, câu giao nguyên trạng. Bảy thư mục kia có tệp cùng tên.
- [Anthropic – Hướng dẫn của xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md): mất hộp chữ, macro, công thức; hàm nên né.
- [Anthropic – Hướng dẫn của pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md): lưới ảnh, chuyển màu, bước soát, font bị thay.
- [Anthropic – Hướng dẫn của pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md): việc làm được, nhận dạng chữ, ô đen.
- [Anthropic – Hướng dẫn của docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md): khổ A4, đoạn trống, không làm Google Docs.
- [Anthropic – Hướng dẫn của skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md): trợ lý phụ, khác nhau giữa web và Claude Code.
- [Anthropic – Hướng dẫn của canvas-design](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md): ít chữ, một trang, tải thêm font.
- [Anthropic – Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude): gói dùng được, cách bật, tắt, xóa (xem ngày 01/01/2027).
- [Anthropic – Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude): máy ảo, 30 MB, đường ra mạng, cảnh báo lộ dữ liệu (xem ngày 01/01/2027).
- [Anthropic – Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview): gói Pro trở lên, mạng trong Claude Code, chuyện lưu dữ liệu (xem ngày 01/01/2027).
- [Anthropic – Plans & pricing](https://claude.com/pricing): dòng Skills và dòng huấn luyện Opt-out theo gói (xem ngày 01/01/2027).
