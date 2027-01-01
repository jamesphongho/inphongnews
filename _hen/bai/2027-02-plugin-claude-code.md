---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Plugin Claude Code: 10 món và quyền từng món đòi
duong_dan: plugin-claude-code
tu_khoa: plugin Claude Code
mo_ta: 10 plugin Claude Code trong chợ chính thức: món nào tự chạy lệnh trên máy, món nào đẩy mã lên GitHub, giấy phép, ngày sửa và cách gỡ cho sạch.
sapo: Trong 10 plugin Claude Code ở đây, ba món có hook tự chạy lệnh trên máy là hookify, superpowers và security-guidance. Bảy món còn lại không có hook, nhưng code-review và commit-commands có sẵn vài lệnh khỏi hỏi. Cài món nào cũng là giao quyền của chính bạn.
ngay_dang: 2027-02-07
dang_luc: 2027-02-07T07:00+07:00
anh_alt: Ảnh bìa bài plugin Claude Code và quyền từng món đòi
---
## 10 plugin Claude Code, món nào tự chạy lệnh

Plugin là một gói cài một lần, bên trong có thể gồm skill, lệnh gõ tắt, trợ lý phụ và hook. Hook là phần đáng để ý: lệnh chạy sẵn trên máy mỗi khi có sự kiện, Claude không cần quyết định gì.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Làm việc gì | Tự chạy lệnh không | Đụng tới đâu | Giấy phép, lần sửa gần nhất | Vướng ở đâu |
|---|---|---|---|---|---|
| [claude-code-setup](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) | Xem dự án, gợi ý hook, skill, MCP | Không có hook | Đọc dự án, có khai công cụ Bash | Apache 2.0; 03/12/2026 | "Chỉ đọc" là lời dặn, chưa phải khóa |
| [frontend-design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) | Dặn Claude làm giao diện bớt khuôn mẫu | Không có hook | Claude sửa tệp giao diện theo lời dặn | Apache 2.0; 26/10/2026 | Dễ lệch bộ nhận diện sẵn có |
| [claude-md-management](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management) | Soát và sửa tệp CLAUDE.md | Không có hook | Đọc dự án, sửa CLAUDE.md | Apache 2.0; 20/02/2026 | Hơn mười tháng chưa sửa |
| [feature-dev](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/feature-dev) | Làm tính năng mới theo 7 bước | Không có hook | Đọc, sửa mã, tra web | Apache 2.0; 26/10/2026 | Mở nhiều trợ lý cùng lúc, tốn lượt |
| [code-simplifier](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-simplifier) | Dọn mã vừa viết cho gọn | Không hook, nhưng được dặn tự làm | Sửa mã dự án | Apache 2.0; 20/02/2026 | Không có README, chuẩn nghiêng về React |
| [code-review](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review) | Soát pull request bằng nhiều trợ lý | Không hook; lệnh `gh` duyệt sẵn | Đọc pull request, đăng nhận xét lên GitHub | Apache 2.0; 26/10/2026 | Trùng tên lệnh có sẵn của Claude Code |
| [commit-commands](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/commit-commands) | Tạo commit, đẩy mã, mở pull request | Không hook; lệnh `git` duyệt sẵn | Ghi kho trên máy và trên GitHub | Apache 2.0; 26/10/2026 | Lệnh dọn nhánh làm mất việc chưa đẩy |
| [hookify](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/hookify) | Tự đặt luật cảnh báo hoặc chặn lệnh | Có, hook ở 4 thời điểm | Chạy Python trên máy, ghi tệp luật | Apache 2.0; 26/10/2026 | Mặc định chỉ cảnh báo, không chặn |
| [superpowers](https://github.com/obra/superpowers) | Quy trình viết mã: hỏi, lên kế hoạch, kiểm thử | Có, hook lúc mở phiên | Đọc, sửa mã, chạy lệnh, mở trợ lý phụ | MIT; 12/12/2026 | Có phiên tốn lượt hơn dự tính |
| [security-guidance](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance) | Dò lỗ hổng lúc Claude sửa mã | Có, hook ở 4 thời điểm | Gửi phần mã đổi cho mô hình soát | Apache 2.0; 15/12/2026 | Tự cài thêm gói Python, tốn lượt |

## Xếp theo tiêu chí nào

Thứ tự đi từ món ít tự làm tới món tự chạy nhiều. Năm món đầu là lời dặn và trợ lý phụ. Hai món kế có lệnh máy được duyệt sẵn. Ba món cuối có hook. Đây không phải bảng xếp hạng.

Chín món do Anthropic viết, superpowers của Jesse Vincent. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món. Ngày trong bảng là lần sửa mã gần nhất, tính tới 01/01/2027; danh bạ ghi ngày 18/12/2026 cho nhiều món, kể cả hai món có mã đứng yên từ 20/02/2026.

Lượt cài không được tính vào thứ tự. Ngày 01/01/2027 danh bạ ghi frontend-design 1.134.112 lượt, hookify 60.376 lượt; số này đổi mỗi ngày và không nói món nào an toàn. Các plugin github, playwright, context7, serena chỉ bọc lại máy chủ MCP nên không có mặt ở đây.

In-Phong chưa thấy trang nào ghi giá riêng cho từng plugin. Cái tốn là hạn mức Claude.

## Cài plugin là giao quyền gì

Tài liệu bảo mật của Claude Code viết thẳng: plugin chạy được mã tùy ý trên máy bằng quyền của chính bạn. Hook và máy chủ đi kèm chạy ngoài vùng cô lập. Luật cấm bạn đặt chỉ áp lên lệnh do Claude gọi, không áp lên phần mã plugin tự chạy.

Ba chỗ hay bị hiểu nhầm:

- Dấu "Verified" ở danh bạ chỉ xác minh người làm là ai. Nó không bảo đảm mã sạch.
- Nhãn "Can run code without asking" có ở hookify và superpowers, nhưng trang của security-guidance không có dù món này cũng chạy hook. Thiếu nhãn chưa phải là không tự chạy.
- Chợ chính thức bật tự cập nhật sẵn. Mã bạn đọc hôm nay có thể khác mã chạy tuần sau. Tắt ở `/plugin`, mục Marketplaces.

Lệnh và skill còn có thể khai sẵn công cụ được dùng mà khỏi hỏi. Đó là lý do bảng ghi "duyệt sẵn" ở hai món đụng GitHub.

## Từng món đòi gì

### claude-code-setup

**Hợp với:** người mới, chưa biết nên cài gì.

Nó đọc dự án rồi đề xuất một hai món cho mỗi loại: hook, skill, máy chủ MCP, trợ lý phụ. README ghi chỉ đọc, không tạo hay sửa tệp. Nhưng phần khai công cụ có cả Bash, nên lời hứa đó dựa vào việc Claude nghe lời. Gợi ý của nó cũng cần soi lại như mọi plugin khác, vì cài theo là thêm quyền. Đã có bộ cài ổn định thì bỏ qua.

### frontend-design

**Hợp với:** người dựng trang mới chưa có thiết kế.

Cả món chỉ là một trang hướng dẫn, tự bật khi bạn nhờ làm giao diện. Nó dặn Claude chọn hẳn một hướng về màu, chữ, bố cục và chấp nhận mạo hiểm. Dự án đã có bộ màu, font riêng thì phải nói rõ ngay câu đầu, không thì Claude dễ bày ra nét mới. Chữ tiếng Việt cũng phải tự kiểm: font lạ hay thiếu dấu ở "ữ, ặ, ỗ".

### claude-md-management

**Hợp với:** dự án có tệp CLAUDE.md đã cũ.

CLAUDE.md là tệp dặn dò Claude đọc mỗi phiên, để lâu thì lời dặn sai dần. Món này chấm tệp đó, đưa báo cáo, xin duyệt rồi mới sửa. Lệnh `/revise-claude-md` gom điều vừa học trong phiên để ghi thêm, và lệnh này khai sẵn quyền sửa tệp, nên bước xin duyệt chỉ là lời dặn. Nhìn kỹ bản đề xuất trước khi gật, vì một câu sai nằm trong tệp này sẽ theo Claude qua mọi phiên sau. Mã của món sửa lần cuối ngày 20/02/2026.

### feature-dev

**Hợp với:** tính năng lớn, còn nhiều chỗ chưa rõ.

Lệnh `/feature-dev` đi qua bảy bước: hỏi yêu cầu, đọc mã, hỏi lại chỗ mơ hồ, đưa phương án, chờ bạn duyệt rồi mới viết. Riêng bước đọc mã đã mở hai ba trợ lý song song, các trợ lý này còn được tra web. README khuyên đừng dùng cho sửa một dòng, việc nhỏ hay vá gấp.

### code-simplifier

**Hợp với:** dự án React cần dọn mã vừa viết.

Một trợ lý chạy bằng Opus, được dặn tự dọn mã ngay sau khi viết, khỏi đợi bạn nhờ. Lời dặn yêu cầu giữ nguyên chức năng, song không có bước nào bắt chạy kiểm thử. Chuẩn cài sẵn là ES modules và React, ai viết PHP hay Python phải ghi chuẩn của mình vào CLAUDE.md. Claude Code có sẵn lệnh `/simplify` làm việc gần giống, thử lệnh đó trước. Mã của món sửa lần cuối ngày 20/02/2026.

### code-review

**Hợp với:** nhóm soát mã qua pull request GitHub.

Kho và danh bạ tả món này lệch nhau. README và tệp lệnh ghi bốn trợ lý soát cùng lúc, in kết quả ra màn hình, thêm `--comment` mới đăng lên GitHub. Danh bạ ghi năm trợ lý và đăng thẳng. Mốc bỏ lỗi dưới 80 điểm tin cậy có ở README, danh bạ, nhưng tệp lệnh không nhắc. Lệnh `gh pr comment` nằm trong phần duyệt sẵn, nên xem kỹ trước khi chạy ở kho của khách. Cần `gh` đã đăng nhập. Claude Code mọi gói đã có lệnh `/code-review`, làm một mình thì chưa cần cài thêm.

### commit-commands

**Hợp với:** người commit nhiều, đã quen git.

Ba lệnh. `/commit` tạo một commit. `/commit-push-pr` tạo nhánh, commit, đẩy lên, mở pull request trong một lượt, và `git push` đã được duyệt sẵn. Lệnh thứ ba, `/clean_gone`, xóa nhánh trên máy có bản trên GitHub đã mất, dùng kiểu xóa ép, nên commit chưa đẩy ở nhánh đó đi theo luôn. README và danh bạ nói tránh commit tệp `.env`, nhưng ba tệp lệnh không có dòng nào dặn chuyện này: tự xem danh sách tệp trước. README ghi commit và pull request có dòng ghi công Claude Code. Người mới học git chưa nên cài.

### hookify

**Hợp với:** người muốn rào vài lệnh nguy hiểm.

Gõ `/hookify` kèm một câu tả, nó viết ra tệp luật trong thư mục `.claude`. Từ đó mỗi lần Claude gọi công cụ, một đoạn Python chạy để so luật. Luật mặc định chỉ nhắc, muốn cản thật phải đặt `action: block`. Xóa tệp luật là bỏ luật. README ghi giấy phép MIT, còn tệp LICENSE trong thư mục là Apache 2.0, bảng lấy theo tệp LICENSE.

### superpowers

**Hợp với:** người chịu làm theo quy trình kiểm thử trước.

Mười lăm skill cộng một hook nạp quy trình, chạy lúc mở phiên, xóa hoặc nén hội thoại. Claude sẽ hỏi bạn muốn gì, chia kế hoạch, viết kiểm thử trước rồi giao cho trợ lý phụ. Tác giả kể nó có thể tự chạy vài giờ, và nhận có phiên đốt lượt nhiều hơn mong đợi. Phần hình minh họa tải logo từ web của tác giả kèm số bản, tắt bằng biến `SUPERPOWERS_DISABLE_TELEMETRY`. Việc lặt vặt thì không cần.

### security-guidance

**Hợp với:** dự án có đăng nhập, thanh toán.

Ba lớp soát: dò khoảng 37 mẫu nguy hiểm mỗi lần sửa tệp, gửi phần mã đổi cho mô hình lúc cuối lượt, soát sâu khi Claude commit. Hai lớp sau chạy Opus, tính vào hạn mức, mã gửi về máy chủ Anthropic. Tệp như `.env` được chừa ra, nhưng lớp soát lúc commit vẫn mở được mọi tệp trong kho, còn `secrets.yaml` thì gửi như tệp thường. Nó không cản commit và có thể sót lỗi. Danh bạ tả lệch: tám nhóm lỗi, cảnh báo trước khi sửa; tài liệu ghi cảnh báo sau khi sửa. Muốn giữ lớp dò tại máy, đặt `ENABLE_CODE_SECURITY_REVIEW=0`. Mã của khách có điều khoản bảo mật thì hỏi trước khi bật.

## Xem trước và gỡ cho sạch

1. Mở `/plugin`, chọn món, đọc mục "Will install" trước khi bấm cài. Mục này cho biết có hook, không cho biết hook chạy gì.
2. Vào kho, mở `hooks/hooks.json`, `.mcp.json` và thư mục `bin/`. Hai tệp đầu cho thấy thứ sẽ tự chạy ngoài tầm duyệt của bạn.
3. Chỉ muốn nghỉ tạm thì chạy `claude plugin disable <tên>@claude-plugins-official`.
4. Gỡ hẳn: `claude plugin uninstall <tên>@claude-plugins-official`, rồi mở lại các phiên đang chạy. Lúc cài chọn phạm vi dự án thì thêm `--scope project`.

Gỡ xong, tệp cũ còn nằm trong `~/.claude/plugins/cache/` ít nhất 14 ngày. Tệp luật của hookify và những gì đã ghi vào CLAUDE.md thì ở lại dự án, phải tự xóa.

## Chọn nhanh theo nhu cầu

- Chưa biết bắt đầu từ đâu: claude-code-setup.
- Dựng trang giới thiệu mới: frontend-design.
- Claude cứ làm sai lời dặn cũ: claude-md-management.
- Tính năng lớn, cần bàn trước khi viết: feature-dev. Muốn cả kiểm thử: superpowers.
- Soát pull request của nhóm: code-review.
- Chặn lệnh xóa nhầm: hookify, nhớ bật chế độ chặn.
- Dự án có thanh toán: security-guidance, chấp nhận tốn lượt.

## Liên quan gì tới bạn

Dùng Windows thì để ý hookify: nó chỉ gọi đúng lệnh `python3`, trong khi security-guidance tự dò cả `python` và `py -3`. README của hookify bảo gõ `python3 --version` để kiểm. Nếu lệnh đó không chạy, In-Phong suy từ tài liệu hook, chưa chạy thử, là Claude thường vẫn làm tiếp và luật bạn đặt coi như không có. Riêng máy chưa cài Git Bash, thao tác có thể bị chặn lại.

Giao mã cho khách thì coi lại lịch sử commit. Dòng ghi công Claude Code do commit-commands thêm vào sẽ hiện ra ở đó, nên thống nhất với khách từ đầu chuyện dùng AI.

Nhóm vài người chung một gói Claude nên cài từng món một, dùng một tuần rồi mới thêm. Gắn feature-dev, superpowers và security-guidance cùng lúc thì hết hạn mức cũng khó biết do món nào.

## Nguồn

- [Claude Code – Plugin security](https://code.claude.com/docs/en/plugins/security): quyền của plugin, hook ngoài vùng cô lập, gỡ.
- [Claude Code – Install plugins](https://code.claude.com/docs/en/plugins/install): tự cập nhật, tắt, phạm vi cài.
- [Claude Code – Skills](https://code.claude.com/docs/en/skills): công cụ được duyệt sẵn.
- [Claude Code – Hooks](https://code.claude.com/docs/en/hooks): hook hỏng thì sao, trường hợp Windows không có Git Bash.
- [Claude Code – Commands](https://code.claude.com/docs/en/commands): lệnh `/code-review`, `/simplify` có sẵn.
- [Claude Code – Security guidance](https://code.claude.com/docs/en/security-guidance): ba lớp soát, dữ liệu gửi đi.
- [Anthropic – Kho plugin chính thức](https://github.com/anthropics/claude-plugins-official): mã, README, giấy phép, ngày sửa (xem ngày 01/01/2027).
- [Anthropic – Danh bạ frontend-design](https://claude.com/marketplace/plugins/frontend-design): lượt cài (xem ngày 01/01/2027).
- [Anthropic – Danh bạ hookify](https://claude.com/marketplace/plugins/hookify): lượt cài, nhãn tự chạy (xem ngày 01/01/2027).
- [Anthropic – Danh bạ code-review](https://claude.com/marketplace/plugins/code-review): số trợ lý, cách đăng nhận xét (xem ngày 01/01/2027).
- [Anthropic – Danh bạ security-guidance](https://claude.com/marketplace/plugins/security-guidance): trang không có nhãn tự chạy, cách tả lệch kho (xem ngày 01/01/2027).
- [superpowers – Kho của tác giả](https://github.com/obra/superpowers): hook, skill, giấy phép, bản 7.1.0 (xem ngày 01/01/2027).
