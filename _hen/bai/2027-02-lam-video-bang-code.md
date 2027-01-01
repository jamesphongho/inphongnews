---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Làm video bằng code: 6 thư viện và giấy phép
duong_dan: lam-video-bang-code
tu_khoa: làm video bằng code
mo_ta: So 6 thư viện làm video bằng code: viết bằng Python hay JavaScript, giấy phép gì, công ty từ mấy người phải trả tiền, có phải tự cài FFmpeg không.
sapo: Làm video bằng code thì người quen Python xem MoviePy, Manim; người quen web xem HyperFrames, Motion Canvas, Remotion, Revideo. Chỉ Remotion bắt công ty từ 4 người trả tiền. Chưa viết code bao giờ thì không hợp.
ngay_dang: 2027-02-04
dang_luc: 2027-02-04T07:00+07:00
anh_alt: Ảnh bìa bài làm video bằng code, so 6 thư viện và giấy phép
---
## Làm video bằng code: bảng so 6 thư viện

Cả sáu món đều tải về không mất tiền. Khác nhau ở chỗ công ty bạn đông lên thì có phải mua giấy phép hay không, và thư viện còn được cập nhật đều hay đã chậm.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Ngôn ngữ | Giấy phép | Công ty phải trả tiền? | Vướng ở đâu | Bản chính thức mới nhất |
|---|---|---|---|---|---|
| [Manim Community](https://www.manim.community) | Python 3.11 trở lên | MIT | Không | Chuyên hoạt hình toán, viết công thức cần LaTeX | 0.22.1, ngày 27/10/2026 |
| [MoviePy](https://zulko.github.io/moviepy/) | Python 3.9 trở lên | MIT | Không | Chậm hơn FFmpeg, đang thiếu người bảo trì | 2.2.1, ngày 21/05/2025 |
| [HyperFrames](https://hyperframes.heygen.com) | HTML, CSS, JavaScript | Apache 2.0 | Không | Tự cài Node.js 22.19, FFmpeg; mặc định gửi số liệu dùng | 0.10.85, ngày 31/12/2026 |
| [Motion Canvas](https://motioncanvas.io) | TypeScript, JavaScript | MIT | Không | Hơn hai năm chưa có bản chính thức mới | 3.17.2, ngày 14/12/2024 |
| [Remotion](https://www.remotion.dev) | JavaScript, TypeScript với React | Giấy phép riêng | Có, từ 4 người trở lên | Phải đếm người, đếm lượt xuất video | 4.0.553, ngày 30/12/2026 |
| [Revideo](https://github.com/midrender/revideo) | TypeScript | MIT | Không | Từng đứng yên hơn một năm, mặc định gửi số đếm video | 0.11.0, ngày 10/07/2026 |

## Xếp theo tiêu chí nào

Bài không xếp hạng hơn kém. Bảng chia theo ngôn ngữ bạn đang biết, vì học một ngôn ngữ mới tốn công hơn đổi thư viện: hai món Python trước, bốn món web sau. Trong mỗi nhóm xếp theo bảng chữ cái.

In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món. Khai báo thêm: HyperFrames là món In-Phong đang dùng để dựng clip, thứ tự trong bài không dựa vào việc đó; năm món còn lại chưa dùng thử. Số liệu xem ngày 01/01/2027.

Hai chuyện hay bị gộp làm một, bài này tách ra:

- **Giấy phép** cho biết bạn được sao chép, sửa, phát hành lại mã tới đâu. MIT và Apache 2.0 là giấy phép mã nguồn mở quen thuộc, dùng kinh doanh được, kèm điều kiện như giữ dòng bản quyền khi phát hành lại.
- **Điều kiện trả tiền** cho biết công ty cỡ nào phải mua. Chỉ Remotion có phần này. Mã của Remotion ai cũng xem được trên GitHub, nhưng giấy phép là loại riêng.

FFmpeg là chương trình ghép hình và tiếng thành file video, nhiều người mới kẹt ngay khâu cài nó. Theo tài liệu từng món:

- Khỏi tự cài: Remotion có sẵn bên trong; Manim dùng qua một gói Python đi kèm từ bản 0.19.
- Tự tải giúp bạn: MoviePy tải ở lần chạy đầu; Motion Canvas cài cùng bộ xuất video; Revideo tải vào thư mục dự án.
- Phải tự cài: HyperFrames.

## Từng thư viện: làm được gì, kẹt chỗ nào

### Manim Community

**Hợp với:** thầy cô, kênh giải thích toán, khoa học.

Bạn viết "vẽ vòng tròn, biến thành hình vuông", máy vẽ ra từng khung. Đồ thị, mũi tên, công thức chạy theo lời giảng là phần nó được viết ra để làm.

Tên Manim có hai bản khác nhau. Bản gốc 3b1b/manim do tác giả kênh 3Blue1Brown giữ, bản Community tách ra và do cộng đồng chăm. Hướng dẫn cài bản này đem cài bản kia sẽ hỏng, nên xem ví dụ trên mạng phải coi họ dùng bản nào. LaTeX là phần cài thêm, chỉ làm chữ thường thì bỏ qua được. Đang có bản thử 0.30.0a1, người mới cứ dùng bản chính thức. Cần ghép clip quay bằng điện thoại thì sang món kế.

### MoviePy

**Hợp với:** người biết Python, cần cắt ghép hàng loạt.

Có 200 clip sản phẩm cần chèn cùng một logo, cùng đoạn kết: viết một vòng lặp rồi để máy chạy. Thư viện lo cắt, nối, chồng chữ, trộn tiếng, xuất MP4 hoặc GIF.

Bản 2.0 đổi nhiều lệnh so với 1.x. Đoạn code cũ chép trên mạng dễ báo lỗi vì lý do này, và bản 1 đã ngừng chăm. Kho mã có sửa lần gần nhất ngày 26/08/2026, chủ yếu là tài liệu. Trang dự án treo lời tìm thêm người bảo trì. Muốn xem trước ngay lúc viết thì cần thêm ffplay. Video dài, hiệu ứng nhiều thì nên tính trước thời gian chờ.

### HyperFrames

**Hợp với:** người làm web, quen HTML và CSS.

Mỗi cảnh là một trang HTML có gắn mốc thời gian, chương trình mở bằng Chrome chạy ngầm, chụp từng khung rồi đóng thành MP4. Đã biết làm trang web thì không phải học React. Dự án của HeyGen, viết ra để trợ lý viết code cũng dùng được.

Xuất trên máy mình không cần tài khoản. Xuất trên máy chủ của HeyGen và vài tính năng giọng đọc, người ảo thì tính tiền riêng. App Studio là phần riêng cho người không viết code, phải đăng nhập tài khoản HeyGen; bài này chỉ xét thư viện. Phần mềm mặc định gửi số liệu về cách dùng, hãng nói không gửi tên dự án hay nội dung video, tắt được bằng một lệnh.

Số phiên bản còn bắt đầu bằng 0 và gần như ngày nào cũng có bản mới. Dự án làm lâu nên ghi lại đúng bản đang dùng, đừng cập nhật giữa chừng. Ai ngại gõ lệnh thì kẹt ngay từ khâu cài Node.js và FFmpeg, nên bỏ qua món này.

### Motion Canvas

**Hợp với:** người làm clip giải thích có lời đọc.

Viết chuyển động bằng code, còn việc canh khớp với tiếng thì kéo trên trình soạn mở bằng trình duyệt. Cách chia này hợp khi lời đọc đã thu xong và bạn phải nhích từng mốc.

Nhịp cập nhật là điều cần cân nhắc. Sau bản 3.17.2 chỉ có một bản thử vào tháng 2/2025. Lần sửa gần nhất trong kho mã là ngày 02/07/2026, để đổi địa chỉ trang tài liệu. Học chơi, làm vài clip thì được. Dựng hệ thống chạy nhiều năm cho công ty thì nên chọn món còn cập nhật đều.

### Remotion

**Hợp với:** nhóm viết React, cá nhân và công ty nhỏ.

Video là một thành phần React, thay dữ liệu vào là ra video khác. Gần như tuần nào cũng có bản mới. Máy cần Node.js 16 trở lên hoặc Bun.

Cá nhân, tổ chức phi lợi nhuận và công ty tới 3 người được miễn phí, kể cả làm video bán hàng, không bị cắt tính năng. Trường học, cơ quan nhà nước và hiệp hội ngành nghề phải xin hãng đồng ý bằng văn bản mới được dùng bản miễn phí. Công ty từ 4 người thì mua Company License:

- Làm video thủ công: 25 USD mỗi tháng cho mỗi người có dùng Remotion.
- Làm hệ thống tự xuất video: 0,01 USD mỗi lần xuất, tối thiểu 100 USD mỗi tháng.

Hãng đếm theo tổng số người của công ty. Công ty 20 người, chỉ một người làm video thủ công vẫn phải mua, và mua một suất 25 USD. Bản 5.0 chưa ra; điều khoản của bản đó ghi rõ người sáng lập và người làm thuê ngoài cũng tính vào số người, và hãng nói trước giờ vẫn định tính như vậy. Ai đang ở mức 3, 4 người nên đọc điều khoản bản 5.0 trước khi nâng cấp. Phần xuất video ngay trong trình duyệt của người xem có gửi số liệu về hãng, không tắt được.

### Revideo

**Hợp với:** lập trình viên dựng dịch vụ tự xuất video.

Revideo tách ra từ Motion Canvas, file giấy phép còn giữ dòng bản quyền của dự án gốc. Hướng đi thì khác: gọi một hàm là xuất video, không cần mở trình soạn, chia một video cho nhiều tiến trình chạy song song được.

Từ tháng 5/2025 tới cuối tháng 6/2026 kho mã gần như đứng yên, rồi mới ra bản 0.11.0. Lần sửa gần nhất là ngày 15/07/2026. Gói đếm số video đã xuất là ẩn danh, muốn tắt thì đặt biến `DISABLE_TELEMETRY=true`. Người chỉ cần làm vài clip lẻ sẽ thấy món này thừa.

## Chọn nhanh theo nhu cầu

- Chưa viết code bao giờ: dừng ở đây, tìm phần mềm dựng video kéo thả. Học lập trình chỉ để ra một clip thì lỗ thời gian.
- Biết Python, có sẵn clip cần cắt ghép: MoviePy.
- Biết Python, làm bài giảng có công thức: Manim Community.
- Biết HTML, CSS, không biết React: HyperFrames.
- Biết React, công ty tới 3 người: Remotion.
- Công ty từ 4 người, không muốn trả phí giấy phép: năm món còn lại.
- Cần canh chuyển động theo lời đọc: Motion Canvas.
- Dựng máy chủ xuất video bằng TypeScript: Revideo, hoặc Remotion nếu chịu phí.

## Liên quan gì tới bạn

Làm bằng code có lời khi một khuôn lặp lại nhiều lần: 50 sản phẩm cùng kiểu clip, bảng giá đổi mỗi tuần, tên khách thay trong từng video. Một clip làm một lần rồi thôi thì dựng tay nhanh hơn.

Nhận làm video cho khách bằng Remotion thì coi bạn giao cái gì. Giao file MP4, hãng chỉ đếm người bên bạn. Giao luôn bộ mã cho khách tự chạy, hãng cộng người của cả hai bên. Ghi điều này vào báo giá ngay từ đầu, kẻo sau này khách hỏi ai trả 25 USD mỗi tháng.

Tiếng Việt nên thử trước khi viết cả dự án. Xuất năm giây với câu "Ưu đãi Tết, giảm đậm, mỗi người một phần" bằng đúng font định dùng. Dấu bị cắt, chữ rớt sang font khác là thấy liền. Cũng kiểm luôn font, nhạc, hình: giấy phép của thư viện không bao mấy thứ đó.

Trước khi giao việc cho cả nhóm, lưu ba thứ vào thư mục dự án: tên thư viện kèm số phiên bản, bản sao file LICENSE của đúng phiên bản đó, và ngày tải về. Hai năm nữa hãng có đổi điều khoản, bạn vẫn biết mình đã nhận mã theo điều khoản nào.

## Nguồn

- [Manim Community – GitHub](https://github.com/ManimCommunity/manim): giấy phép MIT, khác bản 3b1b/manim (xem ngày 01/01/2027).
- [Manim Community – LICENSE](https://github.com/ManimCommunity/manim/blob/HEAD/LICENSE): nguyên văn MIT (xem ngày 01/01/2027).
- [Manim Community – Releases](https://github.com/ManimCommunity/manim/releases): bản 0.22.1, bản thử 0.30.0a1 (xem ngày 01/01/2027).
- [Manim Community – Bản 0.19.0](https://github.com/ManimCommunity/manim/releases/tag/v0.19.0): dùng FFmpeg qua gói Python (xem ngày 01/01/2027).
- [Manim Community – Hướng dẫn cài](https://github.com/ManimCommunity/manim/blob/main/docs/source/installation/uv.md?plain=true): LaTeX là phần cài thêm (xem ngày 01/01/2027).
- [PyPI – manim](https://pypi.org/project/manim/): cần Python 3.11 trở lên (xem ngày 01/01/2027).
- [MoviePy – Tài liệu cài đặt](https://zulko.github.io/moviepy/getting_started/install.html): tự tải FFmpeg, ffplay để xem trước (xem ngày 01/01/2027).
- [MoviePy – GitHub](https://github.com/Zulko/moviepy): Python 3.9, chậm hơn FFmpeg, tìm người bảo trì (xem ngày 01/01/2027).
- [MoviePy – LICENCE](https://github.com/Zulko/moviepy/blob/HEAD/LICENCE.txt): MIT (xem ngày 01/01/2027).
- [PyPI – moviepy](https://pypi.org/project/moviepy/): bản 2.2.1 ngày 21/05/2025 (xem ngày 01/01/2027).
- [MoviePy – Lịch sử sửa mã](https://github.com/Zulko/moviepy/commits): lần sửa 26/08/2026 (xem ngày 01/01/2027).
- [HyperFrames – FAQ](https://hyperframes.heygen.com/faq): miễn phí khi xuất trên máy, phần tính tiền riêng, số liệu gửi đi (xem ngày 01/01/2027).
- [HyperFrames – Quickstart](https://hyperframes.heygen.com/quickstart): đăng nhập app Studio (xem ngày 01/01/2027).
- [HyperFrames – GitHub](https://github.com/heygen-com/hyperframes): cần Node.js 22.19 trở lên và FFmpeg, app Studio không cần viết code (xem ngày 01/01/2027).
- [HyperFrames – LICENSE](https://github.com/heygen-com/hyperframes/blob/HEAD/LICENSE): Apache 2.0 (xem ngày 01/01/2027).
- [HyperFrames – Releases](https://github.com/heygen-com/hyperframes/releases): bản 0.10.85 (xem ngày 01/01/2027).
- [Motion Canvas – Trang chính](https://motioncanvas.io): TypeScript, trình soạn trên trình duyệt (xem ngày 01/01/2027).
- [Motion Canvas – Xuất video](https://motioncanvas.io/docs/rendering/video/): FFmpeg cài cùng bộ xuất (xem ngày 01/01/2027).
- [Motion Canvas – LICENSE](https://github.com/motion-canvas/motion-canvas/blob/HEAD/LICENSE): MIT (xem ngày 01/01/2027).
- [Motion Canvas – Các bản đã ra](https://github.com/motion-canvas/motion-canvas/tags): bản 3.17.2, bản thử tháng 2/2025 (xem ngày 01/01/2027).
- [Motion Canvas – Lịch sử sửa mã](https://github.com/motion-canvas/motion-canvas/commits): lần sửa 02/07/2026 (xem ngày 01/01/2027).
- [Remotion – License & Pricing](https://www.remotion.dev/docs/license/pricing): điều kiện miễn phí, 25 USD, 0,01 USD, mức tối thiểu (xem ngày 01/01/2027).
- [Remotion – LICENSE](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md): ai được miễn phí, kể cả kinh doanh (xem ngày 01/01/2027).
- [Remotion – License FAQ](https://www.remotion.dev/docs/license/faq): công ty 20 người, làm cho khách, trường học và cơ quan nhà nước, gửi số liệu (xem ngày 01/01/2027).
- [Remotion – 5.0 license changes](https://www.remotion.dev/docs/license/5-0-changes): cách đếm người ở bản 5.0 (xem ngày 01/01/2027).
- [Remotion – 5.0 migration](https://www.remotion.dev/docs/5-0-migration): bản 5.0 chưa ra (xem ngày 01/01/2027).
- [Remotion – 4.0 migration](https://www.remotion.dev/docs/4-0-migration): FFmpeg có sẵn bên trong (xem ngày 01/01/2027).
- [Remotion – Tài liệu cài đặt](https://www.remotion.dev/docs/): cần Node.js 16 hoặc Bun (xem ngày 01/01/2027).
- [Motion Canvas – Quickstart](https://motioncanvas.io/docs/quickstart/): chọn TypeScript hoặc JavaScript (xem ngày 01/01/2027).
- [Remotion – Releases](https://github.com/remotion-dev/remotion/releases): bản 4.0.553 (xem ngày 01/01/2027).
- [Revideo – GitHub](https://github.com/midrender/revideo): TypeScript, đếm số video, cách tắt (xem ngày 01/01/2027).
- [Revideo – Trang giới thiệu](https://midrender.com/revideo): tách ra từ Motion Canvas (xem ngày 01/01/2027).
- [Revideo – LICENSE](https://github.com/midrender/revideo/blob/HEAD/LICENSE): MIT, dòng bản quyền motion-canvas (xem ngày 01/01/2027).
- [Revideo – Các bản đã ra](https://github.com/midrender/revideo/tags): bản 0.11.0 (xem ngày 01/01/2027).
- [Revideo – Lịch sử sửa mã](https://github.com/midrender/revideo/commits/main): nhịp cập nhật (xem ngày 01/01/2027).
- [Revideo – FFmpeg](https://midrender.com/revideo/docs/common-issues/ffmpeg): tự tải FFmpeg vào thư mục dự án (xem ngày 01/01/2027).
