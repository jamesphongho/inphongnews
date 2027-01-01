---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Địa chỉ IP là gì, người khác biết IP thì có sao không?
duong_dan: dia-chi-ip-la-gi
tu_khoa: địa chỉ IP là gì
mo_ta: Địa chỉ IP là gì, IP công cộng khác IP nội bộ thế nào, người khác biết IP của bạn thì làm được gì? Kèm cách xem IP trên Windows và khi nào cần để ý.
sapo: Địa chỉ IP là gì? Là dãy số để các máy trên mạng tìm thấy nhau và gửi dữ liệu đúng chỗ. Người khác biết IP của bạn thường chỉ đoán được khu vực và nhà mạng, không ra được tên hay số nhà.
ngay_dang: 2027-01-02
dang_luc: 2027-01-02T19:00+07:00
anh_alt: Ảnh bìa bài giải thích địa chỉ IP là gì
---
## Địa chỉ IP là gì?

Bạn đặt đồ ăn thì phải ghi địa chỉ, người giao mới biết đường mang tới. Mạng internet cũng vậy. Bạn mở một trang web, máy gửi yêu cầu đi kèm địa chỉ IP, trang web dựa vào đó để gửi nội dung về đúng nơi. Không có IP thì không có hồi âm.

Có hai kiểu viết:

- **IPv4**: bốn cụm số cách nhau dấu chấm, như 203.0.113.42. Kiểu này cho khoảng 4,3 tỷ địa chỉ, không đủ cho số thiết bị hiện nay.
- **IPv6**: dài hơn, có cả chữ và dấu hai chấm, ra đời để bù chỗ thiếu đó.

Điện thoại của bạn có thể mang cả hai cùng lúc. Chuyện đó bình thường.

## Vì sao tra ở hai chỗ lại ra hai IP khác nhau?

Lấy một chung cư làm ví dụ. Cả tòa nhà có một địa chỉ ngoài phố, bên trong mỗi căn có số phòng riêng.

- **IP công cộng** là địa chỉ tòa nhà. Nhà mạng cấp cho đường truyền của bạn, trang web nhìn thấy số này.
- **IP nội bộ** là số phòng. Cục phát Wi-Fi tự chia cho từng điện thoại, laptop, tivi trong nhà. Ra ngoài phố không ai dùng số này.

IP nội bộ nằm trong ba dải dành riêng:

| Dải nội bộ | Hay gặp ở |
|---|---|
| 192.168.0.0 tới 192.168.255.255 | Wi-Fi gia đình |
| 10.0.0.0 tới 10.255.255.255 | Công ty, trường học |
| 172.16.0.0 tới 172.31.255.255 | Mạng nội bộ của công ty, máy chủ |

Vì vậy hàng triệu nhà cùng có một máy mang số 192.168.1.5 mà không đụng nhau, như tòa nhà nào cũng có phòng 105.

Nhiều nhà mạng còn gom nhiều khách vào chung một IP công cộng, vì IPv4 không đủ chia. Địa chỉ dạng 100.64 tới 100.127 được dành cho kiểu dùng chung này.

## Xem địa chỉ IP của mình ở đâu?

**IP nội bộ trên Windows 10 và 11:**

1. Mở **Cài đặt > Mạng & internet** (Settings > Network & internet).
2. Chọn **Wi-Fi** rồi bấm vào mạng đang nối. Dùng dây thì chọn **Ethernet**.
3. Tìm dòng **Địa chỉ IPv4** (IPv4 address).

Thích gõ lệnh thì mở Command Prompt, gõ `ipconfig` và nhấn Enter. Dòng IPv4 Address là IP của máy, dòng Default Gateway là địa chỉ cục Wi-Fi.

**IP công cộng:** gõ `what is my IP` vào Google. Google ghi rằng tính năng này chỉ có bằng tiếng Anh, nên gõ tiếng Việt có thể không hiện.

## Người khác biết IP của mình thì làm được gì?

Mọi trang web bạn mở đều thấy IP công cộng của bạn. Đó là cách mạng hoạt động, chưa phải là bị lộ.

| Họ muốn | Có được không? |
|---|---|
| Đoán bạn ở vùng nào | Được, cỡ thành phố hoặc tỉnh, có khi sai |
| Biết nhà mạng bạn dùng | Được |
| Ra tên, số nhà, số điện thoại | Không. Chỉ nhà mạng biết IP đó cấp cho khách nào |
| Đọc tin nhắn, xem ảnh trong máy | Không, chỉ có IP thì chưa đủ |
| Chặn bạn vào trang của họ | Được |
| Gửi dồn dập dữ liệu làm mạng bạn nghẽn | Có thể, hay gặp trong giới chơi game |
| Dò xem cục Wi-Fi có cổng nào mở | Có thể. Cục Wi-Fi còn mật khẩu mặc định thì nguy hiểm thật |

Google so IP với mã vùng điện thoại: dựa vào đó đoán được khu vực chung. Dùng mạng di động thì vị trí đoán ra càng dễ lệch. Bạn đang ở Cần Thơ mà trang web báo Thành phố Hồ Chí Minh là chuyện thường.

Một IP công cộng có thể đứng sau cả nhà hoặc rất nhiều thuê bao. Biết số tòa nhà chưa biết ai ở phòng nào.

## IP có đổi không?

Có. Phần lớn đường truyền gia đình dùng **IP động**: nhà mạng cho mượn một địa chỉ, lúc khác có thể đổi sang số khác. Khởi động lại cục mạng đôi khi ra số mới, đôi khi vẫn số cũ.

**IP tĩnh** thì cố định, thường do công ty thuê để chạy máy chủ hoặc cho chi nhánh nối về. Gia đình lướt web, xem phim không cần.

## Liên quan gì tới bạn

Nếu có người nhắn "tao có IP của mày, biết nhà mày rồi" để dọa, khả năng cao họ chỉ biết tên tỉnh. Đừng chuyển tiền, đừng đôi co. Chụp lại màn hình tin nhắn, chặn tài khoản, bị đe dọa nhiều lần thì mang ảnh chụp tới công an phường, xã.

Việc đáng làm hơn là giữ cái cửa tòa nhà:

- Đổi mật khẩu quản trị của cục Wi-Fi, đừng để mật khẩu mặc định của hãng. Nhà mạng lắp thì nhờ kỹ thuật viên đổi giúp.
- Tắt phần quản lý từ xa của cục Wi-Fi nếu bạn không dùng tới.
- Nhà có camera thì đặt mật khẩu riêng cho camera và cập nhật ứng dụng của nó.

Có trang web chặn nhầm IP của bạn, phải gọi tổng đài của họ thì đọc số tra được trên Google. Số bắt đầu bằng 192.168 là IP nội bộ, họ không tra ra gì.

## Nguồn

- [Google – How IP addresses work on Google](https://support.google.com/websearch/answer/1696588?hl=en): IP dùng để làm gì, đoán được khu vực chung, cách tra IP công cộng.
- [Cloudflare – What is My IP Address?](https://www.cloudflare.com/learning/dns/glossary/what-is-my-ip-address/): IPv4, IPv6, IP động và IP tĩnh.
- [RFC 1918 – Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918.txt): ba dải IP nội bộ.
- [RFC 6598 – Shared Address Space](https://www.rfc-editor.org/rfc/rfc6598.txt): dải 100.64.0.0/10 cho nhà mạng dùng chung.
- [Microsoft – Essential Network Settings and Tasks in Windows](https://support.microsoft.com/vi-vn/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows): chỗ xem địa chỉ IPv4.
- [Microsoft – Be safer over wireless connections](https://support.microsoft.com/en-us/windows/security/be-safer-over-wireless-connections): đổi mật khẩu mặc định, tắt quản lý từ xa của cục phát Wi-Fi.
