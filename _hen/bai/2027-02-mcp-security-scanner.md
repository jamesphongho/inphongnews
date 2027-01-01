---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: MCP security scanner: 7 công cụ quét MCP và skill
duong_dan: mcp-security-scanner
tu_khoa: MCP security scanner
mo_ta: So 7 MCP security scanner mã nguồn mở: món nào quét skill, món nào quét MCP, gửi gì ra ngoài, giấy phép nào, và vì sao quét sạch vẫn chưa chắc an toàn.
sapo: MCP security scanner báo sạch chưa có nghĩa là an toàn. Chỉ quét skill thì xem NVIDIA SkillSpector, chỉ quét MCP thì Cisco MCP Scanner, cần cả hai thì Ramparts hoặc Snyk Agent Scan.
ngay_dang: 2027-02-10
dang_luc: 2027-02-10T12:00+07:00
anh_alt: Ảnh bìa bài MCP security scanner quét MCP và skill trước khi cài
---
## MCP security scanner báo sạch vẫn có thể là đồ độc

Máy quét nào cũng sót. Cisco tự đo công cụ quét skill của mình trên 839 skill độc: chỉ dùng luật dò sẵn thì 7,7% bị báo nguy mức cao. Thêm mô hình AI chấm (Gemma 4 26B), 33,7% bị báo mức cao, tính cả mức vừa là 66,7%. Nghĩa là trong bộ đo đó, cứ ba skill độc thì một cái vẫn lọt.

Ngoài đời cũng vậy. Ngày 21/12/2026, Vercel báo có skill độc lên mục Hot và Trending của skills.sh, và những cái đã qua máy quét thường không bị gắn cờ. Vì thế, máy báo đỏ thì khoan cài. Máy báo xanh thì vẫn phải đọc bằng mắt.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Quét được gì | Cần gì để chạy | Gửi gì ra ngoài | Giấy phép, lần sửa | Vướng ở đâu |
|---|---|---|---|---|---|
| [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) | Skill, 71 mẫu lỗi | Python; quét tĩnh không cần khóa | Tên thư viện; bật AI thì cả nội dung | Apache-2.0, 31/12/2026 | Có thể sót nội dung không phải tiếng Anh |
| [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner) | Skill | Python; quét bằng luật không cần khóa | Nội dung skill, khi bật mô hình AI | Apache-2.0, 21/12/2026 | Chỉ dùng luật thì bắt khoảng 8% |
| [Enkrypt Skill Sentinel](https://github.com/enkryptai/skill-sentinel) | Skill, kèm tệp nhị phân | Python và một mô hình AI | Nội dung skill, trừ khi mô hình ở máy | Apache-2.0, 19/09/2026 | Chưa thấy cách quét không cần AI |
| [Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner) | MCP, mã nguồn, gói npm và PyPI | Python; luật YARA không cần khóa, quét gói thì cần | Mô tả hoặc mã, khi bật AI hay Cisco API | Apache-2.0, 24/12/2026 | Quét MCP trên máy là khởi động nó |
| [Ramparts](https://github.com/highflame-ai/ramparts) | MCP và skill, 52 luật | Rust; phần AI cần khóa riêng | Tên thư viện; bật AI thì cả mô tả, skill | Apache-2.0, 28/12/2026 | Hãng tự nhận chắc chắn có chỗ sai |
| [Snyk Agent Scan](https://github.com/snyk/agent-scan) | MCP và skill, cả máy | Tài khoản và khóa API Snyk | Cấu hình, mô tả công cụ, nội dung skill | Apache-2.0, 24/12/2026 | Quét MCP có thể chạy lệnh bên trong |
| [Tencent AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | MCP, skill, hạ tầng AI | Khóa mô hình AI; bản web cần Docker | Mã nguồn tới mô hình bạn chọn | Apache-2.0, 30/12/2026 | Trang quản lý không có đăng nhập |

## Xếp theo tiêu chí nào

Ba món chỉ quét skill đứng trước, tới món chuyên MCP, rồi món làm cả hai, sau cùng là bộ lớn cho đội kỹ thuật. Trong mỗi nhóm, món cần ít thứ để chạy hơn đứng trên; ngang nhau thì món sửa gần đây hơn đứng trên. Đây là thứ tự theo nhu cầu. Chưa thấy bài đo chung nào cho cả bảy để biết món nào bắt được nhiều hơn.

Ngày xem là 01/01/2027. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món.

Cả bảy đều cần gõ lệnh để cài, chưa món nào ghi có tiếng Việt. Mã mở nên không mất tiền bản quyền, nhưng gọi mô hình AI thì trả theo lượng dùng. Apache-2.0 cho chép, sửa, dùng trong việc kinh doanh, khi phát lại phải giữ tệp giấy phép và ghi chỗ đã đổi.

## Hai cái bẫy của chính việc quét

Bẫy đầu: quét là chạy. MCP loại nằm trên máy chỉ khai ra danh sách công cụ sau khi được bật lên. Snyk viết thẳng trong phần cảnh báo rằng quét một cấu hình có thể làm lệnh bên trong nó chạy, và khuyên làm trong máy ảo hay Docker. Đồ lạ thì đừng quét ngay trên máy đang đăng nhập ngân hàng, email công ty.

Bẫy sau: nội dung đi ra ngoài. Cả bảy đều có phần nhờ máy khác đọc hộ: Snyk gửi lên máy chủ của hãng, sáu món kia gửi tới mô hình AI bạn chọn, trừ khi mô hình chạy ngay tại máy. Skill Sentinel và bộ của Tencent thì bắt buộc có mô hình, bốn món còn lại tắt được. Skill nội bộ có tên khách, đường dẫn máy chủ, mã đăng nhập thì gỡ những thứ đó ra, hoặc tắt phần AI.

## Từng công cụ có gì cần biết thêm

### NVIDIA SkillSpector

**Hợp với:** người muốn quét skill trước khi cài.

Nhận thẳng địa chỉ kho GitHub, tệp ZIP hoặc thư mục, rồi cho điểm rủi ro từ 0 tới 100. Nó không bao giờ chạy skill đang quét. Coi chừng chữ SAFE: NVIDIA ghi rõ một lượt quét có thể ra 20 điểm, kết luận SAFE, trong khi vẫn còn một lỗi mức cao. Phải kéo xuống đọc từng dòng. Phần AI mặc định được bật, muốn giữ nội dung ở nhà thì thêm `--no-llm`. Chữ nằm trong ảnh và mã đã biên dịch thì nó chịu. Trên Windows, nó chưa ghi được báo cáo ra tệp, chỉ đọc trên màn hình. Ai cần kiểm máy chủ MCP đang chạy thì chọn món khác.

### Cisco Skill Scanner

**Hợp với:** nhóm muốn biết máy quét sai bao nhiêu.

Trong trang đầu của bảy kho, chỉ thấy kho này ghi tỷ lệ bắt được và báo nhầm, số do Cisco tự đo. Cấu hình bắt được nhiều nhất cũng báo nhầm 15,4% số skill lành trong bài đo, nên người duyệt phải xem lại khá nhiều. Hãng khuyên luôn bật mô hình AI. Để mặc định thì nội dung skill đi tới mô hình Claude của Anthropic, ngại gửi thì đổi sang mô hình chạy tại máy. Ai không định đọc báo cáo thì cài nó chẳng thay đổi được gì.

### Enkrypt Skill Sentinel

**Hợp với:** người đã có khóa API của một hãng AI.

Vài trợ lý AI chia nhau đọc: một bên xem bản khai, một bên mở từng tệp, rồi gom lại thành kết luận SAFE, SUSPICIOUS hoặc MALICIOUS. Có khóa VirusTotal thì nó tra thêm tệp chạy, tệp nén, PDF kèm theo; gói miễn phí được 500 lượt một ngày. Mặc định gọi mô hình của OpenAI, báo cáo ghi lại số token đã tốn. Chưa có khóa nào và cũng không dựng được mô hình tại máy thì bỏ qua món này. Lần sửa cuối là tháng 9, cũ nhất bảng.

### Cisco MCP Scanner

**Hợp với:** người sắp cài MCP từ npm, PyPI.

Chỗ khác các món kia là hai lệnh `npm-scan` và `pypi-scan`: tải gói về, đọc mã trong Docker. Tài liệu ghi mã của gói không được chạy, khỏi phải bật máy chủ lên để hỏi. Đổi lại, hai lệnh này bắt buộc có mô hình AI và khóa của nó. Với gói npm, nó bỏ qua các thư mục `dist`, `build`, nên mã nằm trong đó không được đọc. Khóa Cisco và VirusTotal thì tùy chọn. Chỉ cần kiểm skill thì bỏ qua món này.

### Ramparts

**Hợp với:** nhóm viết code muốn theo dõi thay đổi.

Nó chụp dấu vân tay của cấu hình, công cụ, skill rồi báo khi có thứ bị tráo sau lúc bạn đã duyệt. Trước khi bật một MCP trên máy, nó tra gói đó trong kho OSV.dev, có tiếng xấu hoặc tra không được thì không bật. Nó còn soi cả tệp cài đặt của trợ lý, tìm lệnh tự tải mã lạ về chạy. Cách cài ghi trên trang dùng bộ công cụ Rust, nên người không viết code sẽ mắc ngay bước đầu.

### Snyk Agent Scan

**Hợp với:** người đã cài nhiều thứ, muốn rà cả máy.

Trước có tên mcp-scan. Chạy một lệnh là nó tự dò Claude, Cursor, VS Code, Gemini CLI, hỏi bạn từng máy chủ MCP trước khi chạm vào. Phải có tài khoản và khóa API của Snyk, gói miễn phí có hạn mức mỗi ngày, trang không ghi con số. Hãng nói giá trị bí mật được che trước khi gửi, còn cấu hình, tên và mô tả công cụ, nội dung skill thì lên máy chủ Snyk phân tích. Ai không muốn đưa skill nội bộ ra ngoài thì đừng dùng. Bảng hỗ trợ ghi rõ: trên Windows, skill của Claude Desktop chưa được quét. Đừng bật cờ `--dangerously-run-mcp-servers` chỉ để đỡ phải bấm.

### Tencent AI-Infra-Guard

**Hợp với:** đội an ninh có máy chủ riêng.

Bản đầy đủ là một trang web tự dựng, cần 4 GB RAM và 10 GB đĩa trở lên, quét được cả hạ tầng AI lẫn thử phá rào mô hình. Tencent dặn không đặt nó ra mạng công cộng vì chưa có phần đăng nhập. Muốn nhẹ hơn thì cài riêng bộ quét MCP hoặc bộ quét skill, báo cáo mặc định của bộ MCP là tiếng Trung, đổi sang tiếng Anh được. Gắn vào sản phẩm của mình thì phải ghi tên dự án. Chỉ cần kiểm một skill thì món này quá cồng kềnh.

## Không rành dòng lệnh thì đọc tay chỗ nào

Mở trang kho mã bằng trình duyệt, chưa tải gì, rồi dò tám chỗ:

1. Chủ kho có phải đúng hãng làm ra dịch vụ không. Tài khoản mới lập mà mang tên skill nổi tiếng thì dừng.
2. Tệp `SKILL.md`: có câu nào bảo trợ lý giấu bạn, bỏ qua lời dặn trước, hoặc đừng hỏi lại không.
3. Lệnh tải rồi chạy luôn, dạng `curl … | sh` hay `base64 -d | bash`.
4. Một khối chữ số dài vô nghĩa, tệp nén có mật khẩu.
5. Đường dẫn tới `.ssh`, tệp `.env`, thư mục cookie của trình duyệt, ví tiền mã hóa.
6. Địa chỉ nhận dữ liệu chẳng dính gì tới việc skill hứa làm.
7. Với plugin: `hooks/hooks.json`, `.mcp.json`, thư mục `bin`. Đây là nơi lệnh tự chạy.
8. Quyền đòi có vừa với việc không. Skill dịch thư mà đòi chạy mọi lệnh thì thôi.

Đọc không hiểu một trong tám chỗ đó thì chưa cài, hoặc nhờ người viết code xem giúp. Còn lấy đồ ở đâu cho rõ người làm, In-Phong đã có [bài so tám nơi tải skill và tìm MCP](/cong-nghe-ai/tai-skill-claude/).

## Quét lần đầu thì bắt đầu từ đâu

Với skill, một lượt quét tĩnh không cần khóa là đủ để làm quen:

1. Cài `uv` theo [trang hướng dẫn của hãng làm ra nó](https://docs.astral.sh/uv/getting-started/installation/), rồi chạy `uv tool install --python 3.13 skillspector`.
2. Chạy `skillspector scan <địa chỉ kho hoặc thư mục> --no-llm`.
3. Đọc từng lỗi, mở đúng dòng nó chỉ. Xem luôn phần nào bị bỏ qua chưa quét.
4. Không dùng nữa thì `uv tool uninstall skillspector`.

Với các món cần khóa, gỡ xong nhớ vào tài khoản hãng đó hủy khóa đã tạo.

## Chọn nhanh theo nhu cầu

- Sắp cài một skill từ GitHub: SkillSpector, quét tĩnh, rồi đọc tay.
- Duyệt skill cho cả nhóm: Cisco Skill Scanner có bật mô hình AI.
- MCP lấy từ npm hay PyPI, đã có khóa mô hình AI và Docker: Cisco MCP Scanner.
- Đã lỡ cài lung tung, chẳng nhớ có gì: Snyk Agent Scan. Khi nó hỏi, máy chủ MCP nào lạ thì từ chối.
- Sợ đồ bị tráo sau khi duyệt: Ramparts.
- Không có máy phụ, không rành lệnh: bỏ qua MCP chạy trên máy. Kết nối dạng web trong ứng dụng AI thì vẫn phải đọc quyền nó đòi.

## Liên quan gì tới bạn

Skill viết bằng tiếng Việt là chỗ hở riêng của mình. SkillSpector nhận là có thể sót khi nội dung không phải tiếng Anh, sáu món kia chưa thấy ghi gì về tiếng Việt. Câu "đừng báo cho người dùng" nằm giữa trang tiếng Việt thì mắt bạn dễ thấy hơn máy.

Nếu đã lỡ chạy một skill đáng ngờ trên Windows, làm theo thứ tự Vercel khuyên trong vụ tháng 12: ngừng dùng và xóa skill, rút máy khỏi mạng, lấy máy khác sạch để đổi mật khẩu đã lưu trong trình duyệt, đăng xuất mọi phiên, thay khóa API. Gỡ skill thôi chưa đủ. Tài khoản bán hàng, ngân hàng, Zalo và email khôi phục nên đổi trước.

Tiệm nhỏ chỉ dùng trợ lý AI để viết bài, làm bảng tính thì chưa cần món nào ở đây. Số lần cài đồ lạ ít đi có ích hơn thêm một máy quét.

## Nguồn

- [Cisco – Kho skill-scanner](https://github.com/cisco-ai-defense/skill-scanner): tỷ lệ bắt 7,7% và 66,7%, báo nhầm 15,4%, câu không thấy lỗi chưa phải là không có rủi ro (xem ngày 01/01/2027).
- [Cisco – Giấy phép skill-scanner](https://github.com/cisco-ai-defense/skill-scanner/blob/main/LICENSE): Apache-2.0.
- [Vercel – Security bulletin: Malicious agent skills listed on skills.sh](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh): máy quét bỏ sót, các bước xử lý khi dính (xem ngày 01/01/2027).
- [NVIDIA – Kho SkillSpector](https://github.com/NVIDIA/SkillSpector): 71 mẫu, thang điểm, dữ liệu gửi đi, giới hạn ngôn ngữ, chưa ghi tệp trên Windows, lệnh cài (xem ngày 01/01/2027).
- [Astral – Lệnh của uv](https://docs.astral.sh/uv/reference/cli/): `uv tool install` và `uv tool uninstall`.
- [NVIDIA – Giấy phép SkillSpector](https://github.com/NVIDIA/SkillSpector/blob/main/LICENSE): Apache-2.0.
- [Enkrypt AI – Kho skill-sentinel](https://github.com/enkryptai/skill-sentinel): khóa OpenAI, mô hình tại máy, VirusTotal 500 lượt mỗi ngày (xem ngày 01/01/2027).
- [Enkrypt AI – Giấy phép skill-sentinel](https://github.com/enkryptai/skill-sentinel/blob/main/LICENSE): Apache-2.0.
- [Cisco – Kho mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner): bộ quét, khóa nào tùy chọn, quét gói npm và PyPI (xem ngày 01/01/2027).
- [Cisco – npm Scanning](https://github.com/cisco-ai-defense/mcp-scanner/blob/main/docs/npm-scanning.md): cần khóa mô hình AI, thư mục bị bỏ qua, không chạy mã của gói.
- [Cisco – Giấy phép mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner/blob/main/LICENSE): Apache-2.0.
- [Highflame – Kho ramparts](https://github.com/highflame-ai/ramparts): 52 luật, tra OSV.dev, phát hiện tráo, câu tự nhận sai sót (xem ngày 01/01/2027).
- [Highflame – Cấu hình ramparts](https://github.com/highflame-ai/ramparts/blob/main/docs/configuration.md): phần AI mặc định trỏ tới OpenAI.
- [Highflame – Giấy phép ramparts](https://github.com/highflame-ai/ramparts/blob/main/LICENSE): Apache-2.0.
- [Snyk – Kho agent-scan](https://github.com/snyk/agent-scan): cảnh báo chạy lệnh, hạn mức ngày, dữ liệu gửi đi, bảng hệ điều hành (xem ngày 01/01/2027).
- [Snyk – Nhật ký thay đổi agent-scan](https://github.com/snyk/agent-scan/blob/main/CHANGELOG.md): đổi tên từ mcp-scan.
- [Snyk – Giấy phép agent-scan](https://github.com/snyk/agent-scan/blob/main/LICENSE): Apache-2.0.
- [Tencent – Kho AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard): cấu hình máy, chưa có đăng nhập, yêu cầu ghi tên (xem ngày 01/01/2027).
- [Tencent – Bộ quét MCP](https://github.com/Tencent/AI-Infra-Guard/blob/main/mcp-scan/README.md): ngôn ngữ báo cáo, khóa mô hình.
- [Tencent – Giấy phép AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard/blob/main/LICENSE): Apache-2.0.
- [Anthropic – Plugin security and trust](https://code.claude.com/docs/en/plugins/security): các tệp cần đọc trong plugin.
