---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Tải skill Claude và MCP ở đâu cho rõ nguồn
duong_dan: tai-skill-claude
tu_khoa: tải skill Claude
mo_ta: Tải skill Claude và tìm MCP ở 8 nơi: ai được đưa đồ lên, nơi đó soát tới đâu, nhãn Verified nghĩa là gì, giấy phép nào và cách gỡ cho sạch.
sapo: Tải skill Claude thì có kho anthropics/skills, Claude Marketplace, skills.sh. Tìm MCP thì có GitHub MCP Registry, Glama, PulseMCP. Nhãn ở đó chủ yếu cho biết ai làm ra, chưa nơi nào cam đoan món bạn tải về là an toàn.
ngay_dang: 2027-02-08
dang_luc: 2027-02-08T19:00+07:00
anh_alt: Ảnh bìa bài tải skill Claude và tìm MCP ở nơi rõ nguồn
---
## Tải skill Claude và MCP: tám nơi, ai đưa đồ lên

Skill là thư mục hướng dẫn cho Claude làm một loại việc, có khi kèm mã. MCP là đầu nối để Claude chạm vào ứng dụng, tệp, dữ liệu bên ngoài. Tám nơi dưới mục này đều xem được mà không cần đăng nhập, và chưa thấy nơi nào có giao diện tiếng Việt.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Tìm được gì | Ai được đưa lên | Nơi đó soát tới đâu | Giấy phép, lần sửa | Vướng ở đâu |
|---|---|---|---|---|---|
| [skills.sh](https://www.skills.sh/) | Skill, bảng ghi khoảng 1,88 triệu mục | Bất kỳ ai, có người cài là hiện | Ba hãng quét tự động | Công cụ cài: MIT, 29/12/2026 | Tháng 12/2026 có skill độc lên bảng thịnh hành |
| [Claude Marketplace](https://claude.com/marketplace/plugins) | 2.671 plugin, gồm skill và kết nối | Người có gói Claude trả tiền | Quét tự động, một phần được người thử | Tùy từng mục | Nhãn đã xác minh không phải kiểm an ninh |
| [claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 57 thư mục plugin (In-Phong đếm) | Nay chỉ còn nhận đồ của Anthropic | Chỉ kiểm thư mục nằm trong kho | Kho: Apache-2.0, 18/12/2026; plugin xem riêng | Plugin chạy mã bằng quyền của bạn |
| [anthropics/skills](https://github.com/anthropics/skills) | 19 skill (In-Phong đếm) | Anthropic | Chưa thấy ghi cách soát | Ghi theo từng thư mục, 22/12/2026 | Bản để minh họa, một thư mục thiếu giấy phép |
| [Glama](https://glama.ai/mcp/servers) | Hơn 158.000 máy chủ MCP | Chủ kho GitHub; gom thêm từ Official MCP Registry | Hãng tự tả: dựng thử trong máy ảo | Ghi ở từng mục | Chỉ hơn 21.300 mục có nhãn Claimed |
| [PulseMCP](https://www.pulsemcp.com/servers) | 22.358 máy chủ MCP | Ai gửi danh mục MCP của mình | Ghi là có kiểm, không nói kiểm gì | Chưa thấy ghi trong danh sách | Nhãn Verified chỉ nói ai làm |
| [GitHub MCP Registry](https://github.com/mcp) | 1.453 máy chủ MCP | Đối tác, cộng đồng; phải xin GitHub | Chưa thấy công bố tiêu chí chọn | Xem ở kho mã từng mục | Còn là bản xem trước |
| [Official MCP Registry](https://registry.modelcontextprotocol.io/) | MCP, chưa thấy ghi tổng số | Ai chứng minh được tên miền hoặc GitHub | Chỉ kiểm chủ tên, không quét mã | Đang chuyển MIT sang Apache-2.0, 01/01/2027 | Bản xem trước; máy chủ có lỗ hổng vẫn để lại |

## Xếp theo tiêu chí nào

Nơi có skill đứng trước, nơi chỉ có MCP đứng sau. Trong mỗi nhóm, chỗ nhiều mục đứng trên, riêng Official MCP Registry nằm cuối vì trang không ghi tổng số. Đứng trên nghĩa là đông hơn, và càng đông thì càng phải tự soát kỹ.

Hai con số 57 và 19 do In-Phong tự đếm thư mục trên GitHub ngày 01/01/2027, hai kho đó không ghi tổng. Số 57 gồm 43 thư mục trong `plugins` và 14 trong `external_plugins`.

Claude Marketplace, claude-plugins-official và anthropics/skills đều của Anthropic, hãng làm ra Claude. Cách quét ở đó là lời hãng tự nói, chưa thấy công bố tỷ lệ sót.

Mỗi nơi được xem ba điều: ai đưa đồ lên, ai soát, nhãn có nghĩa gì. Ngày xem là 01/01/2027, số mục đổi mỗi ngày. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món.

Hai chỗ hay gặp trong bài cũ không vào bảng: Smithery nay thuộc Arcade, phần trung chuyển đã tắt từ 31/10; kho danh bạ MCP của Docker bị khóa chỉ đọc từ 16/12/2026.

## Nhãn "Verified" mỗi nơi một nghĩa

Đọc phần định nghĩa thì mỗi nhà nói một chuyện:

- **Claude Marketplace:** với kết nối, Anthropic cho chạy thử từng công cụ xem có đúng và hợp chính sách ở thời điểm duyệt. Hãng ghi rõ đó không phải kiểm an ninh, người làm có thể đổi công cụ sau khi được duyệt.
- **PulseMCP:** họ cho rằng máy chủ do đúng công ty hoặc người sở hữu dịch vụ làm ra, dựa vào danh mục đặt trên tên miền của bên đó hoặc tự xem. "Not verified" chỉ là chưa xác nhận.
- **Glama:** "Claimed" và "Official" nói về người giữ mục đó. Điểm chữ A, B chấm giấy phép, chất lượng mô tả, mức chăm sóc.
- **Official MCP Registry:** không có dấu tích. Cái tên kiểu `io.github.tên/…` cho biết người đăng nắm đúng tài khoản GitHub hay tên miền đó.

Gom lại thì nhãn trả lời câu "ai làm". Câu "có hại không" vẫn để ngỏ.

## Từng nơi có gì cần biết thêm

### skills.sh

**Hợp với:** người biết đọc mã, cần đồ ngách.

Trang do Vercel làm, xếp hạng theo lượt cài. Ngày 21/12/2026 chính Vercel báo skill độc đã lên mục Hot và Trending, mang đúng tên các skill nổi tiếng, dụ trợ lý chạy mã lấy mật khẩu, cookie trình duyệt và ví tiền mã hóa trên Windows. Theo Vercel, những cái đã qua quét thường không bị gắn cờ. Họ đã gỡ nguồn surge.sh, phần nằm trên GitHub lúc đó còn đang dò. Lệnh cài gửi số liệu ẩn danh, tắt bằng `DISABLE_TELEMETRY=1` thì mất luôn bước hỏi kết quả quét. Người mới nên tránh bảng thịnh hành. Mục Official giúp biết chủ kho là hãng nào, nội dung vẫn phải tự đọc.

### Claude Marketplace

**Hợp với:** người dùng Claude trên web, không đụng dòng lệnh.

Plugin trong danh bạ được quét tự động ở từng phiên bản. Kết nối mang nhãn Community thì chỉ được sàng qua bằng máy, chưa ai xem sâu. Cấp quyền xong, kết nối có thể đọc và ghi trong phạm vi tài khoản bạn ở dịch vụ kia. Máy chủ của bên thứ ba xử lý dữ liệu ra sao thì Anthropic ghi là họ không kiểm soát. Plugin lấy từ địa chỉ ngoài hay tự tải lên nằm ngoài vòng quét này. Ai giữ giấy tờ của khách mà chưa rõ bên làm kết nối là ai thì khoan nối.

### claude-plugins-official

**Hợp với:** người gõ Claude Code mỗi ngày.

Claude Code tự thêm kho này ở lần mở đầu tiên trong cửa sổ lệnh. Hai trang của Anthropic đang kể lệch nhau: tài liệu nói phần lớn mục trong danh sách là của đối tác và người ngoài, còn trang kho nói nơi này chỉ chứa đồ của Anthropic và danh sách đang rút dần đồ bên ngoài. Mở kho ra vẫn thấy thư mục `external_plugins`, có đồ bên ngoài đưa vào từ trước. Trang kho ghi Anthropic không kiểm soát được máy chủ MCP, tệp hay phần mềm nằm trong plugin. Móc lệnh và máy chủ MCP đi kèm chạy ngoài vùng cách ly, nên ai chỉ cần một bản hướng dẫn ngắn thì đừng rước cả plugin.

### anthropics/skills

**Hợp với:** người muốn đọc trước rồi mới tải.

Kho nhỏ, mở từng tệp trên trình duyệt là thấy hết. Trong 19 thư mục, 18 cái có tệp giấy phép Apache 2.0. Riêng doc-coauthoring không có tệp nào, muốn chép lại cho công ty thì nên bỏ qua món đó. Bốn skill Word, Excel, PowerPoint, PDF thì Claude trên web tự dùng khi bật mục chạy mã, khỏi tải. In-Phong có bài riêng về [tám skill làm giấy tờ trong kho này](/cong-nghe-ai/skill-cho-claude/). Cần đồ cho nghề hẹp thì kho này quá ít món.

### Glama

**Hợp với:** người muốn so nhiều máy chủ MCP cùng loại.

Glama tự tả cách soát: dựng máy chủ trong máy ảo cách ly, xem nó có mò vào khóa SSH, kho cookie hay gửi dữ liệu đi lạ không. Thứ bị xếp là rủi ro thì hiện ngay trên trang của mục đó. Hãng viết rằng người đăng phải chứng minh quyền trên kho mã, nhưng cũng gom lại mọi thứ của Official MCP Registry, và số mục mang nhãn Claimed chỉ chừng 13%. Điểm chất lượng của họ chấm lời mô tả công cụ, đừng đọc thành điểm an toàn. Ai chỉ cần vài kết nối phổ biến sẽ thấy ngợp.

### PulseMCP

**Hợp với:** người cần lọc nhanh đồ do chính chủ làm.

Bộ lọc Verified giúp bỏ bớt bản do người ngoài viết cho các dịch vụ quen tên. Người làm gửi địa chỉ danh mục MCP của mình, PulseMCP ghi là kiểm từng máy chủ rồi mới đăng nhưng không nói kiểm những gì. Trang có nhận tài trợ và nói sẽ gắn chữ Sponsored. Tìm giấy phép thì phải đi tiếp sang kho mã. Ai cần biết máy chủ có lén gửi dữ liệu không sẽ chẳng thấy câu trả lời ở đây.

### GitHub MCP Registry

**Hợp với:** người quen xem kho mã trên GitHub.

Theo bài GitHub viết tháng 10/2025, người làm đăng lên Official MCP Registry trước, rồi gửi thư xin GitHub đưa vào đây. GitHub gọi là danh sách tuyển chọn nhưng chưa thấy trang nào nói tuyển theo điều gì. Từ mỗi mục đi thẳng về kho mã, ở đó thấy được giấy phép, lần sửa cuối, lỗi người khác báo. Nút Install được tả là để cài vào VS Code, chưa thấy nói gì tới Claude. Ai chỉ dùng Claude trên web thì chỗ này ít giúp được.

### Official MCP Registry

**Hợp với:** người muốn đối chiếu tên gốc của máy chủ.

Tên nghe chính thức, mức kiểm lại mỏng, và trang còn ghi là bản xem trước. Chính sách ở đó khuyên người dùng cứ coi như gần như không có kiểm duyệt: chỉ gỡ mã độc, nội dung phi pháp, rác, đồ hỏng. Phần quét an toàn được đẩy cho npm, PyPI và các danh bạ lấy lại dữ liệu. Dùng để tra một cái tên thì được, đi dạo tìm đồ thì nên sang chỗ khác.

## Soát một món trước khi bấm cài

1. Nhìn chủ kho trước, tên skill sau. Kẻ xấu chép y nguyên tên skill, chỗ lộ ra là địa chỉ kho.
2. Đi từ trang của chính dịch vụ. Cần MCP của Notion thì vào trang trợ giúp Notion, bấm link ở đó.
3. Mở tệp `LICENSE`. Không có tệp này, trang cũng không ghi giấy phép, thì coi như chưa được phép chép cho người khác dùng.
4. Xem ngày sửa cuối và mục lỗi. Cả năm không ai đụng thì nên tìm món khác.
5. Đọc `SKILL.md` từ đầu tới cuối. Với plugin, đọc thêm `hooks/hooks.json`, `.mcp.json` và thư mục `bin`.
6. Gặp câu bắt chạy lệnh tải từ một địa chỉ lạ, hoặc một khối chữ số dài không đọc được, thì dừng.

Có cả công cụ quét tự động cho việc này, nhưng chúng cũng sót, nên vẫn phải đọc bằng mắt.

## Đưa skill lên Claude và gỡ ra

Trên web, nén riêng thư mục có tệp `SKILL.md` thành ZIP, vào Plugins, bấm Add rồi Upload plugin. Thanh bên còn ghi Customize thì vào Customize, Skills, dấu cộng, Create skill, Upload a skill. Mục chạy mã trong Settings, Capabilities phải đang bật. Với Claude Code, chép thư mục vào `~/.claude/skills/`.

Gỡ thì tùy thứ đã cài:

- Skill trong Claude Code: xóa đúng thư mục của nó. Skill đồng bộ từ web thì phải tắt trên web, xóa tay nó sẽ tự tải lại.
- Plugin trên web: mở plugin đó, vào menu của nó, chọn Remove.
- Plugin trong Claude Code: chạy `claude plugin uninstall <tên>`, rồi mở lại các phiên đang chạy. Tệp cũ còn nằm trên đĩa ít nhất 14 ngày.
- Kết nối MCP: bấm Disconnect, sau đó vào dịch vụ kia thu hồi quyền của Claude. Gỡ plugin không tự hủy phần đăng nhập này.

## Chọn nhanh theo nhu cầu

- Chưa từng cài skill: mở anthropics/skills, đọc một món cho quen mắt.
- Cần nối Gmail, Notion, Slack trên web: Claude Marketplace, rồi đọc [bảng quyền của từng ứng dụng văn phòng](/cong-nghe-ai/ket-noi-claude-voi-google-drive/).
- Viết code: claude-plugins-official, xem thêm [plugin Claude Code và quyền từng món đòi](/cong-nghe-ai/plugin-claude-code/).
- Tìm MCP: GitHub MCP Registry để đi tới kho mã, Glama để xem ghi chú rủi ro, PulseMCP để biết ai làm.
- Cần thứ rất lạ: skills.sh, và chỉ cài khi đọc hiểu hết.

## Liên quan gì tới bạn

Có người gửi bạn gói "trọn bộ 500 skill" nén ZIP qua nhóm Facebook, Zalo thì khoan giải nén. Qua vài tay là mất dấu tác giả, giấy phép và ngày sửa. Hỏi người gửi đúng một câu: "link kho gốc đâu?". Không có link thì khỏi mở.

Vụ tháng 12 nhắm vào Windows, nên văn phòng dùng Windows càng phải để ý. Máy có lưu mật khẩu ngân hàng, trang bán hàng, Zalo công ty trong trình duyệt thì đừng lấy làm chỗ thử skill lạ. Thử trên máy cũ không đăng nhập gì.

Công ty nên có một danh sách ngắn: món nào, chủ kho nào, ai duyệt, ngày nào. Có sự cố là biết ngay máy nào dính.

## Nguồn

- [Vercel – Security bulletin: Malicious agent skills listed on skills.sh](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh): skill độc trên mục Hot và Trending, máy quét bỏ sót, nhắm vào Windows, phần đã gỡ (xem ngày 01/01/2027).
- [skills.sh – Trang chủ](https://www.skills.sh/): số mục trên bảng xếp hạng (xem ngày 01/01/2027).
- [skills.sh – Documentation](https://www.skills.sh/docs): không bảo đảm chất lượng hay an toàn, cách xếp hạng.
- [skills.sh – Official](https://www.skills.sh/official): mục này gom đồ của chính hãng làm ra công nghệ.
- [Vercel – Kho skills, phần xử lý sự cố](https://github.com/vercel-labs/skills/blob/main/docs/troubleshooting.md): số liệu ẩn danh, tắt thì mất bước hỏi kết quả quét.
- [Vercel – Giấy phép công cụ skills](https://github.com/vercel-labs/skills/blob/main/LICENSE): MIT.
- [Anthropic – Claude Marketplace](https://claude.com/marketplace/plugins): 2.671 mục (xem ngày 01/01/2027).
- [Anthropic – Connector verification](https://claude.com/docs/connectors/verification): nghĩa của nhãn Verified, Community, Custom; dữ liệu do bên thứ ba xử lý.
- [Anthropic – Plugins](https://claude.com/docs/plugins/overview): quét tự động từng phiên bản, phần không được quét, cách gỡ trên web.
- [Anthropic – Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish): người gửi cần gói trả tiền (xem ngày 01/01/2027).
- [Anthropic – Kho claude-plugins-official](https://github.com/anthropics/claude-plugins-official): chỉ còn đồ của Anthropic, phạm vi kiểm, lần sửa 18/12/2026, số thư mục do In-Phong đếm (xem ngày 01/01/2027).
- [Anthropic – Giấy phép claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/main/LICENSE): Apache-2.0.
- [Anthropic – Anthropic's marketplaces](https://code.claude.com/docs/en/plugins/anthropic-marketplaces): phần lớn mục là của đối tác, tự thêm ở lần mở đầu.
- [Anthropic – Plugin security and trust](https://code.claude.com/docs/en/plugins/security): plugin làm được gì trên máy, tệp cần đọc, cách gỡ, 14 ngày.
- [Anthropic – Kho anthropics/skills](https://github.com/anthropics/skills): câu để minh họa, tệp giấy phép từng thư mục, số thư mục do In-Phong đếm (xem ngày 01/01/2027).
- [Anthropic – Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude): tải ZIP lên, mục chạy mã.
- [Anthropic – Extend Claude with skills](https://code.claude.com/docs/en/skills): thư mục skill, cách xóa.
- [Anthropic – Use connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities): kết nối nhận đúng quyền của tài khoản, nút Disconnect.
- [Glama – Danh sách máy chủ MCP](https://glama.ai/mcp/servers): hơn 158.000 mục, hơn 21.300 mục Claimed (xem ngày 01/01/2027).
- [Glama – How Glama indexes the MCP ecosystem](https://glama.ai/mcp/methodology): dựng thử, soi hành vi, chấm điểm, gom từ Official MCP Registry.
- [PulseMCP – MCP Server Directory](https://www.pulsemcp.com/servers): 22.358 mục, nghĩa của nhãn Verified (xem ngày 01/01/2027).
- [PulseMCP – Submit your AI catalog](https://www.pulsemcp.com/submit): cách gửi, câu kiểm trước khi đăng.
- [PulseMCP – Editorial Disclosure Policy](https://www.pulsemcp.com/editorial-disclosure): tài trợ và bài hợp tác.
- [GitHub – MCP Registry](https://github.com/mcp): 1.453 mục (xem ngày 01/01/2027).
- [GitHub – Model Context Protocol](https://docs.github.com/en/copilot/concepts/customizations/mcp): danh sách tuyển chọn, bản xem trước.
- [GitHub – How to find, install, and manage MCP servers](https://blog.github.com/ai-and-ml/generative-ai/how-to-find-install-and-manage-mcp-servers-with-the-github-mcp-registry/): nút cài vào VS Code, gửi thư xin đưa vào danh sách.
- [MCP – The MCP Registry](https://modelcontextprotocol.io/registry/about): kiểm chủ tên, giao phần quét cho nơi khác.
- [MCP – Moderation Policy](https://modelcontextprotocol.io/registry/moderation-policy): gỡ gì, không gỡ gì.
- [MCP – Giấy phép kho registry](https://github.com/modelcontextprotocol/registry/blob/main/LICENSE): chuyển từ MIT sang Apache-2.0.
- [Smithery – Trang chủ](https://www.smithery.ai/): đã thuộc Arcade, phần tắt từ 31/10.
- [Docker – Kho mcp-registry](https://github.com/docker/mcp-registry): khóa chỉ đọc ngày 16/12/2026.
