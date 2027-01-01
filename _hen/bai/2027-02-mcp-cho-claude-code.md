---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: MCP cho Claude Code: 9 món từ kho của hãng
duong_dan: mcp-cho-claude-code
tu_khoa: MCP cho Claude Code
mo_ta: 9 MCP cho Claude Code xếp từ món chỉ đọc tài liệu tới món xóa được cả cơ sở dữ liệu, kèm giấy phép, giá, ngày sửa và cách bớt quyền từng món.
sapo: MCP cho Claude Code nên gắn trước là hai món chỉ đọc tài liệu, Microsoft Learn và Context7. Playwright, Chrome DevTools điều khiển trình duyệt. GitHub, Supabase, Firebase xóa được dữ liệu thật, phải thu hẹp quyền trước khi nối.
ngay_dang: 2027-02-06
dang_luc: 2027-02-06T07:00+07:00
anh_alt: Ảnh bìa bài MCP cho Claude Code và quyền đọc ghi của từng món
---
## 9 MCP cho Claude Code, món nào đọc, món nào xóa được

MCP là cổng nối để Claude Code gọi sang công cụ khác: tra tài liệu, mở trình duyệt, chạy câu SQL. Chín món này đều lấy từ kho hoặc trang của chính bên làm ra, và thứ cần xem trước là cột ghi, sửa, xóa.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Đọc được gì | Ghi, sửa, xóa được gì | Giấy phép, lần sửa gần nhất | Giá | Vướng ở đâu |
|---|---|---|---|---|---|
| [Microsoft Learn MCP](https://github.com/MicrosoftDocs/mcp) | Tài liệu công khai của Microsoft | Không ghi gì | CC BY 4.0, phần mã MIT; 17/12/2026 | Không tính phí | Ngoài công nghệ Microsoft thì vô ích |
| [Context7](https://github.com/upstash/context7) | Tài liệu thư viện trên máy chủ của hãng | Không ghi gì | MIT; 31/12/2026 | Miễn phí 1.000 lệnh gọi/tháng; Pro 10 USD/người/tháng | Tài liệu do cộng đồng góp, hãng không bảo đảm đúng |
| [Serena](https://github.com/oraios/serena) | Mã nguồn trong thư mục dự án | Sửa, đổi tên, xóa đoạn mã trên máy | GPL 3.0 trở lên; 28/12/2026 | Bản mã mở miễn phí; plugin JetBrains trả tiền | Hãng dặn đừng cài qua chợ plugin |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Trang web nó mở ra | Bấm, gõ, tải tệp lên, chạy mã | Apache 2.0; 28/12/2026 | Chưa thấy trang ghi phí | Mặc định giữ lại đăng nhập trên máy |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Trang, mạng, bảng lỗi, bộ nhớ của Chrome | Bấm, gõ, tải tệp lên, chạy mã | BSD 3 điều khoản; 30/12/2026 | Chưa thấy trang ghi phí | Mặc định gửi thống kê dùng cho Google |
| [Sentry MCP](https://mcp.sentry.dev/) | Lỗi, hiệu năng, dự án trong tài khoản Sentry | Phân loại lỗi, quản lý dự án | FSL 1.1 (Apache 2.0); 31/12/2026 | Gói Developer miễn phí, một người dùng | Ứng dụng phải gắn Sentry từ trước |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | Kho mã, issue, pull request | Ghi tệp, gộp nhánh, xóa tệp, xóa kho | MIT; 23/12/2026 | Mọi gói GitHub dùng được | Mã truy cập rộng thì Claude cũng rộng quyền |
| [Supabase MCP](https://supabase.com/docs/guides/ai-tools/mcp) | Bảng, dữ liệu, nhật ký của dự án | Chạy SQL, đổi bảng, tạo và tạm ngưng dự án | Apache 2.0; 30/12/2026 | Miễn phí 2 dự án; Pro từ 25 USD/tháng | Không chọn dự án thì mở hết mọi dự án |
| [Firebase MCP](https://firebase.google.com/docs/ai-assistance/mcp-server) | Firestore, người dùng, cấu hình dự án | Xóa cơ sở dữ liệu, xóa bản sao lưu, gửi thông báo | MIT; 31/12/2026 | Gói Spark không mất tiền | Chưa thấy trang ghi chế độ chỉ đọc |

## Xếp theo tiêu chí nào

Thứ tự đi từ quyền hẹp tới quyền rộng. Hai món đầu chỉ tra tài liệu công khai. Serena đụng mã trong máy. Hai món kế tiếp cầm trình duyệt. Bốn món cuối đi vào tài khoản và dữ liệu thật của bạn. Đứng sau không có nghĩa là dở hơn, chỉ là phải khóa kỹ hơn.

Ngày ở cột giấy phép là lần sửa kho gần nhất, tính tới 01/01/2027. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món.

Kho `modelcontextprotocol/servers-archived` không có ở đây vì người giữ kho ghi không bảo trì nữa.

## Nguy cơ chung: chữ lạ sai khiến được Claude

Tài liệu Claude Code ghi rõ: máy chủ nào kéo nội dung từ ngoài về đều có thể đưa theo câu lệnh giấu sẵn. Một issue, một trang web, một dòng khách gõ vào ô ghi chú đều là chữ người lạ viết, và Claude đọc hết. Anthropic cũng nói hãng không kiểm tra bảo mật máy chủ MCP nào.

Chỗ dễ hớ là chế độ duyệt. Từ bản 2.1.283, phiên mở trong cửa sổ lệnh mặc định chạy auto mode: một mô hình xét từng thao tác thay bạn, ít khi dừng lại hỏi. Nối món ghi được vào dữ liệu thật thì nên mở phiên bằng `claude --permission-mode default` để tự tay duyệt.

Hai món đứng riêng thì ít lo, gắn chung lại thành nguy hiểm. Playwright đọc trang lạ, Supabase đọc bảng khách: câu lệnh giấu ở trang kia đủ để xúi Claude mang dữ liệu bảng này ra ngoài.

## Từng món: làm được gì, mất gì

### Microsoft Learn MCP

**Hợp với:** người viết .NET, Azure, Power Platform.

Có ba công cụ: tìm bài, lấy trọn một bài, tìm mẫu mã. Không phải đăng nhập, máy chủ cũng không giữ thông tin hồ sơ người dùng, thứ đi ra ngoài là câu tra của Claude. Kho bài được làm mới trọn vẹn mỗi ngày một lần. Người viết PHP, Flutter hay làm WordPress gắn vào cũng để không.

### Context7

**Hợp với:** người hay gặp Claude viết hàm đã bỏ.

Claude hỏi tài liệu theo số bản thư viện, không có đúng bản thì nhận bản gần nhất. Hãng ghi chỉ gửi câu tra và tên thư viện, không gửi mã; việc giữ khóa, mật khẩu ngoài câu tra lại dựa vào lời dặn mô hình. Phần để mở chỉ là lớp nối, máy chủ và bộ gom tài liệu thì đóng. Hết 1.000 lệnh gọi trong tháng, gói miễn phí bị chặn, mỗi ngày được thêm 20 lượt. Gói Pro gồm 2.000 lệnh gọi mỗi người, vượt thì tính 5 USD cho 1.000 lệnh. Tài liệu từ kho riêng tư cần gói Pro.

### Serena

**Hợp với:** người sửa dự án lớn, nhiều tệp.

Nó hiểu mã theo hàm, lớp, biến, nhờ vậy đổi tên một hàm thì các chỗ gọi tới cũng đổi theo. Hỗ trợ hơn 40 ngôn ngữ. Serena có cả công cụ chạy lệnh, khi đi với Claude Code thường được tắt sẵn. Trang bảo mật của dự án nói thẳng: nó coi máy, mô hình và kho mã đều đáng tin, chỉ môi trường cô lập mới chặn được hết hậu quả ngoài ý muốn. Dự án vài chục tệp chưa cần tới. Nhúng mã Serena vào phần mềm bán ra thì đọc kỹ GPL.

### Playwright MCP

**Hợp với:** người cần thử luồng đặt hàng, đăng nhập.

Claude đi lại từng bước như khách: thêm vào giỏ, điền mẫu, xem trang báo gì. Hãng ghi món này không phải hàng rào bảo mật, và công cụ `browser_run_code_unsafe` ngang với cho chạy mã tùy ý trên máy. Thử ở trang cần đăng nhập thì thêm `--isolated`, đóng trình duyệt là phiên đó mất theo. Với trợ lý viết mã, README gợi ý cân nhắc bản dòng lệnh kèm skill vì tốn ít ngữ cảnh hơn. Cần Node.js 20 trở lên.

### Chrome DevTools MCP

**Hợp với:** người tìm lý do trang web chậm.

Món này soi bên trong trang: từng yêu cầu mạng, lỗi trong bảng điều khiển, bộ nhớ, thời gian tải. Lúc đo hiệu năng, địa chỉ trang có thể được gửi sang dịch vụ CrUX của Google, tắt bằng `--no-performance-crux`. Thống kê dùng thì tắt bằng `--no-usage-statistics`. Mặc định nó mở một hồ sơ Chrome riêng, lần sau dùng lại chứ không xóa; muốn xóa khi đóng thì thêm `--isolated`. Nối vào Chrome đang mở bằng `--autoConnect` thì Claude với tới mọi cửa sổ của hồ sơ đó, hộp thư đang mở cũng vậy.

### Sentry MCP

**Hợp với:** nhóm đã theo dõi lỗi bằng Sentry.

Claude kéo lỗi đang có trong tài khoản về rồi dò chỗ hỏng trong mã. Đăng nhập bằng OAuth, khỏi chép khóa. Hãng khuyên khóa vào một dự án bằng cách thêm tên tổ chức và tên dự án vào cuối địa chỉ; bớt thêm quyền bằng `?access=inspect,triage`. Giấy phép FSL cấm lấy mã làm dịch vụ cạnh tranh, sau hai năm mới chuyển sang Apache 2.0, nên chưa phải mã nguồn mở theo nghĩa chặt. Nội dung lỗi hay chứa chữ khách gõ vào, coi như chữ lạ.

### GitHub MCP Server

**Hợp với:** người làm việc qua issue, pull request.

Nhóm công cụ bật sẵn có cả `delete_repository`. Mã truy cập mang quyền `delete_repo` thì Claude xóa được cả kho. Tạo mã riêng, bỏ quyền đó, mỗi dự án một mã như GitHub khuyên. Xóa từng tệp thì không cần tới quyền ấy. Chỉ cần đọc thì nối vào địa chỉ đuôi `/readonly`, hãng ghi bộ lọc này thắng các cài đặt khác. Kho công khai thì bật thêm lockdown để lọc chữ của người không có quyền đẩy mã; hãng nói đây chưa phải hàng rào quyền. Công cụ dính tới trợ lý Copilot trên mây đòi gói trả tiền. Làm một mình với một kho nhỏ thì lệnh `git` là đủ.

### Supabase MCP

**Hợp với:** người dựng ứng dụng trên dự án Supabase thử.

Claude đọc cấu trúc bảng, viết câu SQL rồi chạy luôn. Tài liệu của hãng kể đúng ca đáng sợ: khách viết vào phiếu hỗ trợ lời xúi AI đọc bảng nhạy cảm, lớp bọc chống chuyện này được ghi là chưa kín. Vì thế thêm `project_ref=` để khóa một dự án, `read_only=true` để cấm ghi. Supabase có bước hỏi lại trước câu SQL phá hủy, nhưng chỉ chạy khi ứng dụng hỗ trợ, và hãng nhận rằng bước này có thể bỏ sót. Dự án miễn phí bị tạm ngưng sau một tuần không dùng.

### Firebase MCP

**Hợp với:** người quen Firebase CLI, có dự án nháp.

Nó chạy trên máy bằng đúng tài khoản đã đăng nhập Firebase CLI. Bạn là chủ dự án thì Claude cũng có quyền của chủ. Công cụ xóa cơ sở dữ liệu Firestore nằm cạnh công cụ xóa bản sao lưu, nhầm một lượt là có thể hết đường lui. Nó còn khóa tài khoản người dùng, gửi thông báo đẩy tới máy khách. Thêm `--only auth,firestore` để bớt nhóm công cụ, riêng nhóm lõi luôn có mặt. Mã nguồn còn có cờ `--tools` để chỉ nạp những công cụ bạn kể tên. Dự án chỉ có một bản đang chạy thật thì đừng nối.

## Gắn, bớt quyền và gỡ

1. Lệnh gắn nằm ở trang từng món. Mặc định MCP chỉ có hiệu lực cho bạn, trong dự án đang mở.
2. Gõ `/mcp` để xem món nào đang bật, tắt món chưa cần.
3. Cấm riêng công cụ nguy hiểm trong phần quyền. Ví dụ luật deny `mcp__github__delete_*` chặn `delete_file` và `delete_repository`, với điều kiện máy chủ được đặt tên là `github`. Dấu `*` ở tên công cụ dùng được trong luật deny. Những thao tác xóa nằm trong công cụ tên khác, như xóa nhãn, thì luật này không phủ.
4. Muốn gỡ món có đăng nhập, chạy `claude mcp logout <tên>` trước, rồi `claude mcp remove <tên>`.
5. Vào trang tài khoản của dịch vụ thu hồi quyền. Lệnh logout chỉ hủy được mã đã cấp khi dịch vụ hỗ trợ, còn lệnh remove thì không hủy.

Mở dự án của người khác có tệp `.mcp.json` thì đọc tệp đó trước khi bấm duyệt. Chạy kiểu `claude -p` sẽ nạp luôn, không hỏi.

## Chọn nhanh theo nhu cầu

- Chỉ muốn Claude bớt nhớ nhầm tài liệu: Context7, hoặc Microsoft Learn MCP nếu viết .NET.
- Thử trang đặt hàng tự động: Playwright MCP với `--isolated`.
- Trang tải chậm chưa rõ vì đâu: Chrome DevTools MCP.
- Đổi tên, dời hàm trong dự án lớn: Serena.
- Đọc issue, xem pull request: GitHub MCP Server bản `/readonly`. Cần mở pull request mới nối bản đầy đủ.
- Đụng cơ sở dữ liệu: Supabase MCP có khóa dự án và chỉ đọc. Firebase MCP để dành cho dự án nháp.

## Liên quan gì tới bạn

Nhiều nhóm nhỏ ở Việt Nam nhận làm web bán hàng chỉ có một cơ sở dữ liệu, vừa viết thử vừa chạy thật, trong đó là tên, số điện thoại, địa chỉ giao hàng của khách. Nối MCP vào đó là đưa cả bảng khách cho AI đọc.

Gói miễn phí của Supabase cho hai dự án, vừa đủ tách làm hai: một bản chạy thật không nối, một bản thử với khách bịa. Chỉ chép cấu trúc bảng sang bản thử. Nhớ rằng bản chạy thật ở gói miễn phí vẫn bị tạm ngưng nếu vắng khách cả tuần. Nhận dự án của khách hàng thì hỏi họ trước khi nối, và ghi lại đã cấp mã nào để ngày bàn giao còn thu hồi.

Máy dùng chung ở văn phòng thì nhớ thêm một việc: hồ sơ trình duyệt của Playwright giữ đăng nhập, người ngồi sau mở ra là vào được.

## Nguồn

- [Claude Code – MCP](https://code.claude.com/docs/en/mcp): cảnh báo nội dung ngoài, phạm vi cài, lệnh gỡ.
- [Claude Code – Security](https://code.claude.com/docs/en/security): Anthropic không kiểm tra bảo mật máy chủ MCP.
- [Claude Code – Permission modes](https://code.claude.com/docs/en/permission-modes): chế độ duyệt mặc định.
- [Claude Code – Permissions](https://code.claude.com/docs/en/permissions): luật cấm theo tên công cụ.
- [Microsoft – Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp): phí, đăng nhập, lịch làm mới (xem ngày 01/01/2027).
- [Context7 – Plans](https://context7.com/plans): giá, số lệnh gọi (xem ngày 01/01/2027).
- [Serena – Security](https://oraios.github.io/serena/02-usage/070_security.html): giả định an toàn, môi trường cô lập.
- [Playwright MCP – README](https://github.com/microsoft/playwright-mcp): hồ sơ trình duyệt, cảnh báo bảo mật, giấy phép (xem ngày 01/01/2027).
- [Chrome DevTools MCP – README](https://github.com/ChromeDevTools/chrome-devtools-mcp): dữ liệu gửi Google (xem ngày 01/01/2027).
- [Chrome DevTools MCP – Advanced usage](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/advanced-usage.md): hồ sơ Chrome, nối vào trình duyệt đang mở.
- [Model Context Protocol – servers-archived](https://github.com/modelcontextprotocol/servers-archived): kho không còn bảo trì.
- [Sentry – MCP Server](https://mcp.sentry.dev/): đăng nhập, khóa phạm vi.
- [Sentry – Pricing](https://sentry.io/pricing/): gói Developer (xem ngày 01/01/2027).
- [GitHub – Setting up the GitHub MCP Server](https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp/set-up-the-github-mcp-server): gói nào dùng được (xem ngày 01/01/2027).
- [GitHub MCP Server – README](https://github.com/github/github-mcp-server): công cụ, quyền, chế độ chỉ đọc, lockdown.
- [Supabase – MCP](https://supabase.com/docs/guides/ai-tools/mcp): phạm vi dự án, chỉ đọc, nguy cơ chèn lệnh.
- [Supabase – Pricing](https://supabase.com/pricing): gói Free, Pro (xem ngày 01/01/2027).
- [Firebase – MCP server](https://firebase.google.com/docs/ai-assistance/mcp-server): tài khoản dùng, danh sách công cụ.
- [Firebase – Mã nguồn lệnh mcp](https://github.com/firebase/firebase-tools/blob/main/src/bin/mcp.ts): cờ `--tools`.
- [Firebase – Pricing](https://firebase.google.com/pricing): gói Spark (xem ngày 01/01/2027).
