---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Mbps là gì, gói mạng 300 Mbps tải được bao nhiêu MB?
duong_dan: mbps-la-gi
tu_khoa: Mbps là gì
mo_ta: Mbps là gì, khác MB/s thế nào? Gói 300 Mbps tải tối đa 37,5 MB mỗi giây. Có bảng tính sẵn thời gian tải và cách tìm ra chỗ làm mạng chậm hơn gói cước.
sapo: Mbps là gì? Là số triệu bit truyền trong một giây. Muốn ra số MB tải được mỗi giây thì chia cho 8, nên gói 300 Mbps tải tối đa 37,5 MB/s, thực tế thường thấp hơn.
ngay_dang: 2027-01-19
dang_luc: 2027-01-19T19:00+07:00
anh_alt: Ảnh bìa bài giải thích Mbps là gì
---
## Mbps là gì, khác MB/s chỗ nào?

Lấy hộp phô mai tròn có 8 miếng. Nhà mạng đếm từng miếng, còn máy tính của bạn đếm theo hộp. Cùng một đống phô mai, người đếm miếng luôn báo con số lớn gấp 8 lần.

- **Bit** là một miếng, viết tắt chữ **b** thường. Tốc độ mạng tính bằng Mbps, triệu bit mỗi giây.
- **Byte** là một hộp 8 miếng, viết tắt chữ **B** hoa. Dung lượng tệp và tốc độ tải trong trình duyệt tính bằng MB, MB/s.

Nên cách đổi chỉ có một phép tính: lấy số Mbps chia 8 ra MB/s. Đi ngược lại thì nhân 8.

Nhìn nhầm chữ b với chữ B là lý do hay gặp nhất khiến người ta tưởng bị ăn bớt tốc độ.

## Gói 300 Mbps tải được bao nhiêu MB mỗi giây?

300 chia 8 bằng 37,5 MB/s. Bảng In-Phong tính sẵn, lấy 1 GB bằng 1.000 MB và coi như mạng chạy đủ tốc độ:

| Gói mạng | MB mỗi giây | Tệp 100 MB | Phim 5 GB | Game 50 GB |
|---|---|---|---|---|
| 50 Mbps | 6,25 | 16 giây | 13 phút 20 giây | 2 giờ 13 phút |
| 100 Mbps | 12,5 | 8 giây | 6 phút 40 giây | 1 giờ 7 phút |
| 300 Mbps | 37,5 | 3 giây | 2 phút 13 giây | 22 phút |
| 500 Mbps | 62,5 | 2 giây | 1 phút 20 giây | 13 phút |
| 1.000 Mbps (1 Gbps) | 125 | 1 giây | 40 giây | 7 phút |

Các số đã làm tròn. Ngoài đời lâu hơn, vì đường truyền còn phải chở thêm phần thông tin đi kèm và hiếm khi chạy đủ tốc độ từ đầu tới cuối.

Muốn tự tính cho tệp khác, lấy số MB của tệp nhân 8 rồi chia cho số Mbps. Tệp 750 MB với gói 300 Mbps là 750 × 8 : 300 = 20 giây.

## Đo ra 300 Mbps mà tải tệp chỉ vài MB/s, vì sao?

Trước hết đổi đơn vị. Đo được 300 Mbps và trình duyệt báo 35 MB/s là bình thường, hai số đó gần như một.

Nếu đổi rồi vẫn thấp xa, lần theo đường đi của dữ liệu:

- **Trang cho tải chậm.** Máy chủ bên kia giới hạn mỗi người một mức. Thử tải tệp ở trang khác, nếu nhanh thì mạng nhà bạn không có lỗi.
- **Wi-Fi yếu hoặc đông.** Đo lại khi đứng cạnh router, hoặc cắm dây.
- **Có người dùng chung.** Ba máy cùng tải thì chia nhau một đường truyền.
- **Giờ cao điểm.** Google lưu ý mạng đông nhất vào giờ cao điểm như bữa tối. Đo lại lúc sáng sớm để so.
- **Ổ cứng ghi không kịp.** Máy dùng ổ HDD cũ tải tệp lớn có thể nghẽn ngay ở chỗ này.

## Gói 300 Mbps mà đo mãi chỉ được khoảng 95 thì sao?

Con số dừng quanh 90 tới 95 Mbps, đo lúc nào cũng vậy, thường là dấu hiệu có một khúc chỉ chạy được 100 Mbps. Khúc đó có thể là cổng mạng của router cũ, cổng trên laptop hoặc sợi dây mạng hỏng lõi.

Kiểm tra trên Windows khi đang cắm dây:

1. Bấm **Start**, gõ `powershell`, mở **Windows PowerShell**.
2. Gõ lệnh dưới, nhấn Enter:

`Get-NetAdapter`

3. Nhìn cột **LinkSpeed** ở dòng Ethernet. Ghi `1 Gbps` là tốt. Ghi `100 Mbps` là đúng khúc nghẽn.

Thấy 100 Mbps thì đổi sợi dây khác trước, cắm sang cổng khác của router, rồi chạy lại lệnh. Vẫn 100 thì xem cấu hình router và laptop, một trong hai có thể chỉ có cổng 100 Mbps.

## Nhà mình cần bao nhiêu Mbps?

Mức Netflix khuyên cho một màn hình đang xem:

| Chất lượng | Cần ít nhất |
|---|---|
| HD 720p | 3 Mbps |
| Full HD 1080p | 5 Mbps |
| 4K | 15 Mbps |

Cộng thử một nhà bốn người: một tivi xem 4K là 15, hai điện thoại xem Full HD là 10, một laptop họp video tính dư 5. Tổng cộng 30 Mbps. Gói 300 Mbps còn thừa nhiều cho phần xem phim.

Gói cao có ích khi bạn hay tải game, tải dữ liệu lớn hoặc nhà có nhiều máy chạy cùng lúc. Còn lag game online thường do độ trễ (ping), tính bằng mili giây. Tăng Mbps chưa chắc giảm được nó.

Hay gửi video, sao lưu ảnh thì nhìn thêm tốc độ **tải lên** (upload). Trang đo nào cũng báo riêng hai số này.

## Liên quan gì tới bạn

Trước khi gọi tổng đài báo mạng chậm, làm một bảng nhỏ: đo ba lần sáng, chiều, tối, bằng dây cắm thẳng vào router, tắt các máy khác. Ghi lại số Mbps và giờ đo. Đo bằng dây rồi thì đã loại được phần Wi-Fi trong nhà, nhân viên kỹ thuật dò đúng chỗ nhanh hơn.

Hợp đồng ghi 300 Mbps, đo dây đều được 280 thì mạng đang ổn. Lần sau thấy trình duyệt tải 30 MB/s, bạn nhân 8 ra 240 Mbps là biết khỏi phải gọi.

## Nguồn

- [Google – Kiểm tra tốc độ Internet, trợ giúp Google Home và Nest](https://support.google.com/googlehome/answer/6246634?hl=vi): Mbps đo cái gì, các lý do làm số đo lên xuống.
- [NIST – Prefixes for binary multiples](https://physics.nist.gov/cuu/Units/binary.html): 1 byte là 8 bit, 1 MB là 1.000.000 byte.
- [Microsoft Learn – Bit and byte terms](https://learn.microsoft.com/en-us/style-guide/a-z-word-list-term-collections/term-collections/bits-bytes-terms): cách viết Mbps và MBps.
- [Microsoft Learn – Get-NetAdapter](https://learn.microsoft.com/en-us/powershell/module/netadapter/get-netadapter): lệnh liệt kê các card mạng trong máy.
- [Netflix – Tốc độ internet khuyên dùng](https://help.netflix.com/en/node/306): mức Mbps cho từng chất lượng hình.
