---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Wi-Fi 7 là gì, khác Wi-Fi 6 và có cần đổi router không?
duong_dan: wi-fi-7-la-gi
tu_khoa: Wi-Fi 7 là gì
mo_ta: Wi-Fi 7 là gì, nhanh hơn Wi-Fi 6 nhờ đâu, máy bạn đã hỗ trợ chưa và khi nào đổi router mới đáng? Có bảng so sánh và cách kiểm tra bằng một lệnh.
sapo: Wi-Fi 7 là gì? Là đời Wi-Fi ra mắt năm 2024, đường truyền rộng hơn và đi được nhiều băng tần cùng lúc. Gói mạng vài trăm Mbps hoặc máy chưa hỗ trợ thì chưa cần đổi router.
ngay_dang: 2027-01-15
dang_luc: 2027-01-15T07:00+07:00
anh_alt: Ảnh bìa bài giải thích Wi-Fi 7 là gì
---
## Wi-Fi 7 là gì?

Wi-Fi 7 là thế hệ tiếp theo của Wi-Fi 6 và 6E, tên kỹ thuật 802.11be. Wi-Fi Alliance, tổ chức đặt tên và chứng nhận Wi-Fi, giới thiệu nó năm 2024.

Cứ hình dung sóng Wi-Fi như đường phố. Băng tần 2,4 GHz là con hẻm cũ, đi xa được nhưng nhỏ và đông. Băng 5 GHz là đường lớn.

Băng 6 GHz là đại lộ mới mở, rộng và còn vắng. Wi-Fi 7 làm ba việc trên mạng đường đó:

- **Mở rộng mặt đường.** Kênh trên băng 6 GHz rộng tới 320 MHz, gấp đôi mức 160 MHz trước đây.
- **Cho đi nhiều đường một lúc.** Tính năng Multi-Link Operation (MLO) để máy dùng hai, ba băng tần cùng lúc. Đường này kẹt thì còn đường kia.
- **Xếp hàng chặt hơn.** Mỗi chuyến chở thêm dữ liệu, tốc độ truyền tăng khoảng 20% so với kiểu đóng gói của Wi-Fi 6.

## Wi-Fi 7 khác Wi-Fi 6 thế nào?

| | Wi-Fi 6 | Wi-Fi 6E | Wi-Fi 7 |
|---|---|---|---|
| Tên kỹ thuật | 802.11ax | 802.11ax | 802.11be |
| Băng tần | 2,4 và 5 GHz | Thêm 6 GHz | 2,4, 5 và 6 GHz |
| Kênh rộng nhất | 160 MHz | 160 MHz | 320 MHz |
| Dùng nhiều băng cùng lúc | Không | Không | Có |
| Tốc độ lý thuyết | 9,6 Gb/s | 9,6 Gb/s | 46 Gb/s |

Hàng cuối là số tính trên giấy cho thiết bị đủ mọi thứ tốt nhất. Điện thoại, laptop ngoài đời chỉ đạt một phần nhỏ. Microsoft nói trên máy Windows, Wi-Fi 7 có thể nhanh tới 4 lần Wi-Fi 6, và ghi thêm là tùy phần cứng từng hãng.

## Lắp Wi-Fi 7 thì mạng có nhanh hơn không?

Còn tùy đoạn nào đang nghẽn. Từ trang web tới máy bạn có hai chặng: từ nhà mạng vào router, rồi từ router tới máy. Wi-Fi 7 chỉ sửa chặng thứ hai.

Gói cước 300 Mbps thì chặng đầu chỉ cho qua 300 Mbps. Ngồi gần một router Wi-Fi 6, bạn thường đã lấy được gần hết con số đó. Đổi sang Wi-Fi 7, trang web tải cũng chừng ấy.

Lợi ích thấy rõ hơn ở mấy nhà như sau:

- Gói mạng từ 1 Gbps trở lên và máy đã hỗ trợ Wi-Fi 7.
- Chung cư dày đặc sóng, tối nào cũng lag dù gói cước mạnh.
- Hay chép phim, dữ liệu lớn giữa các máy hoặc ổ mạng trong nhà.
- Nhà đông người họp video, chơi game cùng giờ.

Sóng yếu vì cách ba bức tường lại là chuyện khác. Băng 6 GHz đi xuyên tường kém hơn 2,4 GHz, nên đổi một cục router mới chưa chắc cứu được phòng trong cùng. Dời chỗ đặt hoặc thêm điểm phát có ích hơn.

## Máy của bạn đã hỗ trợ Wi-Fi 7 chưa?

Cần đủ ba thứ: router, card Wi-Fi trong máy và hệ điều hành. Với Windows, phải là Windows 11 bản 24H2 trở lên.

1. Bấm **Start**, gõ `cmd`, mở **Command Prompt** (Dấu nhắc Lệnh).
2. Gõ lệnh sau rồi nhấn Enter:

`netsh wlan show drivers`

3. Tìm dòng **Radio types supported**, tức các chuẩn sóng card bắt được. Có `802.11be` là card Wi-Fi 7. Chỉ có `802.11ax` là Wi-Fi 6 hoặc 6E.

Nối xong vào router Wi-Fi 7, vào **Cài đặt > Mạng & internet > Wi-Fi**, mở thuộc tính của mạng đang dùng, xem dòng **Băng tần mạng (kênh)** (Network band (channel)). Hiện hai băng cùng lúc, như 5 GHz và 6 GHz, nghĩa là MLO đang chạy.

Điện thoại thì tra trang cấu hình của hãng theo đúng tên máy, tìm chữ "Wi-Fi 7" hoặc "802.11be".

## Mua router mới cần nhìn gì trên hộp?

- **Có băng 6 GHz không.** Có loại router Wi-Fi 7 chỉ phát 2,4 và 5 GHz. Nó vẫn mang tên Wi-Fi 7 nhưng không có kênh 320 MHz.
- **Có dấu Wi-Fi CERTIFIED 7 không.** Wi-Fi Alliance lưu ý hãng có thể tự ghi hỗ trợ Wi-Fi 7 mà chưa qua chứng nhận. Có dấu này là đã được thử chạy chung với đồ của hãng khác.
- **Cổng mạng bao nhiêu.** Cổng WAN, chỗ cắm dây của nhà mạng, mà chỉ 1 Gbps thì gói cước cao hơn cũng bị chặn lại ở đó. Gói trên 1 Gbps hãy tìm cổng WAN từ 2,5 Gbps.
- **Bảo mật WPA3.** Băng 6 GHz không cho dùng WPA2, mạng có mật khẩu phải để WPA3. Các tính năng riêng của Wi-Fi 7 như MLO cũng đòi WPA3.

Máy cũ vẫn bắt được router Wi-Fi 7 qua băng 2,4 và 5 GHz. Bạn không phải thay cả nhà một lượt. Máy đời cũ nào không thấy mạng thì xem router có đang để bảo mật chỉ WPA3 không, đổi băng 2,4 và 5 GHz sang chế độ chung WPA2/WPA3.

## Liên quan gì tới bạn

Băng 6 GHz ở Việt Nam được mở cho Wi-Fi theo Thông tư 01/2025/TT-BKHCN, có hiệu lực từ 15/5/2025, với đoạn 5925–6425 MHz. Nhờ vậy router Wi-Fi 7 bán chính hãng trong nước mới dùng được đại lộ này. Mỗi nước mở một khác, như Mỹ mở tới tận 7125 MHz. Router xách tay đặt theo nước khác có thể phát vào kênh ngoài đoạn được phép ở mình, nên hỏi bản dành cho Việt Nam.

Trước khi bỏ tiền, thử một việc miễn phí: cắm dây mạng từ router vào laptop rồi đo tốc độ, sau đó đo lại bằng Wi-Fi ở chỗ hay ngồi. Hai số gần nhau thì router cũ vẫn theo kịp gói cước. Wi-Fi thua xa thì hỏi nhà mạng có đổi thiết bị đời mới theo gói bạn đang đóng không.

## Nguồn

- [Wi-Fi Alliance – Wi-Fi (MAC/PHY)](https://www.wi-fi.org/wi-fi-macphy): năm ra mắt, kênh 320 MHz, MLO, mức tăng 20%.
- [Wi-Fi Alliance – Buying a Wi-Fi 7 router? Here is what matters](https://www.wi-fi.org/beacon/jeff-platon/buying-wi-fi-7-router-here-what-matters): khác nhau giữa chữ Wi-Fi 7 trên hộp và dấu chứng nhận.
- [Microsoft – Wi-Fi nhanh hơn và an toàn hơn trong Windows](https://support.microsoft.com/vi-vn/windows/experience/connectivity-networking/faster-and-more-secure-wi-fi-in-windows): yêu cầu Windows 11 24H2, lệnh kiểm tra, cách xem MLO.
- [TP-Link – Best Wi-Fi 7 Routers for Every Budget and Need](https://www.tp-link.com/nordic/blog/3001/tp-link-s-best-wi-fi-7-routers-for-every-budget-and-need/): router Wi-Fi 7 hai băng không có 6 GHz, cổng mạng cho gói cước cao.
- [Cisco Meraki – WPA3 Encryption and Configuration Guide](https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Encryption_and_Authentication/WPA3_Encryption_and_Configuration_Guide): băng 6 GHz và các tính năng Wi-Fi 7 bắt buộc WPA3.
- [Wi-Fi Alliance – Regulations Enabling 6 GHz Wi-Fi](https://www.wi-fi.org/regulations-enabling-6-ghz-wi-fi): đoạn 6 GHz từng nước cho phép, có Việt Nam và Mỹ.
- [Cục Tần số vô tuyến điện – Thông tư 01/2025/TT-BKHCN mở băng tần 6 GHz](https://www.rfd.gov.vn/tin-tuc/Pages/van-ban-moi.aspx?ItemID=3301): độ rộng kênh và tốc độ lý thuyết của Wi-Fi 6E, Wi-Fi 7.
- [Bộ Khoa học và Công nghệ – Mở rộng phổ tần](https://mst.gov.vn/mo-rong-pho-tan-cu-hich-chinh-sach-cho-ha-tang-so-quoc-gia-197260109111301394.htm): dải 5925–6425 MHz, ngày có hiệu lực.
