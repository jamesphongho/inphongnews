---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Wi-Fi không có Internet dù vẫn kết nối: lỗi ở đâu?
duong_dan: wi-fi-khong-co-internet
tu_khoa: Wi-Fi không có Internet
mo_ta: Wi-Fi không có Internet dù máy vẫn báo đã kết nối: cách biết lỗi ở nhà mạng, ở router hay ở máy tính, các lệnh cần gõ và số báo hỏng của nhà mạng.
sapo: Wi-Fi không có Internet thì lấy điện thoại tắt 4G, vào cùng Wi-Fi đó thử. Điện thoại cũng mất mạng là lỗi ở router hoặc nhà mạng. Chỉ máy tính mất mạng thì sửa trên máy tính.
ngay_dang: 2027-01-26
dang_luc: 2027-01-26T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn tìm lỗi khi Wi-Fi không có Internet
---
## Wi-Fi không có Internet nghĩa là đứt ở khúc nào?

Mạng nhà bạn có hai khúc. Khúc đầu từ máy tới router, đi bằng sóng Wi-Fi. Khúc sau từ router ra nhà mạng, đi bằng dây cáp quang. Máy báo "đã kết nối" là khúc đầu thông. Chữ "Không có Internet" cho biết khúc sau đứt, hoặc máy bạn không hỏi được đường đi.

Tắt 4G trên điện thoại, vào cùng Wi-Fi, mở một trang bất kỳ:

| Kết quả | Lỗi nằm ở | Đọc mục |
|---|---|---|
| Mọi thiết bị đều mất mạng | Router, dây quang hoặc nhà mạng | Cả nhà mất mạng |
| Chỉ máy tính này mất mạng | Cài đặt trên máy | Chỉ một máy mất mạng |
| Chỉ một trang không vào được | Trang đó hoặc DNS | Mục DNS |
| Wi-Fi quán, khách sạn | Chưa qua trang chào | Wi-Fi công cộng |

## Cả nhà mất mạng

Nhìn đèn trên cục modem nhà mạng lắp. Với modem cáp quang, đèn **LOS** đỏ hoặc nháy đỏ là mất tín hiệu quang. Lúc này chỉnh máy tính vô ích.

1. Xem sợi dây quang mảnh cắm vào modem có lỏng, gập gắt hay bị chuột cắn không. Đừng nhìn thẳng vào đầu dây.
2. Rút điện modem và router. Chờ ít nhất 30 giây.
3. Cắm modem trước, đợi đèn hết nháy. Rồi mới cắm router. Nhà chỉ có một cục vừa là modem vừa phát Wi-Fi thì cắm lại cục đó là đủ.
4. Chờ vài phút, thử lại bằng điện thoại.

LOS vẫn đỏ thì báo nhà mạng. Đèn bình thường mà cả nhà vẫn không vào được, xem ứng dụng của nhà mạng có báo sự cố khu vực hoặc trễ cước không, rồi gọi họ.

Đừng nhấn lỗ **Reset** nhỏ phía sau. Nút này xóa cấu hình nhà mạng đã cài, bạn có thể mất mạng luôn tới khi kỹ thuật tới.

## Chỉ một máy mất mạng

Làm từ trên xuống, mỗi bước thử mở lại một trang:

1. Tắt Wi-Fi trên máy, bật lại, kết nối lại.
2. Thoát ứng dụng VPN nếu đang chạy.
3. Mở **Cài đặt > Mạng & Internet > Proxy** (Settings > Network & internet > Proxy). Mục proxy thủ công đang bật mà bạn không tự đặt thì tắt.
4. Xem đồng hồ máy. Ngày giờ sai làm nhiều trang báo lỗi bảo mật, trông như mất mạng.
5. Khởi động lại máy.

Chưa được thì cấp lại địa chỉ mạng. Gõ `cmd` vào ô tìm kiếm, chọn **Chạy với tư cách người quản trị** (Run as administrator), gõ từng dòng:

`ipconfig /release`

`ipconfig /renew`

`ipconfig /flushdns`

Máy sẽ rớt mạng vài giây rồi có lại. Dùng điều khiển máy từ xa thì đừng gõ dòng đầu, bạn sẽ mất kết nối với máy đó.

## Hai phép thử để biết chắc

**Xem địa chỉ IP.** Vẫn ở cửa sổ đó, gõ `ipconfig`, tìm phần Wi-Fi và dòng **IPv4 Address**. Số bắt đầu bằng `169.254` nghĩa là router chưa cấp địa chỉ cho máy. Khởi động lại router, hoặc nhờ người quản lý mạng kiểm tra tính năng DHCP.

**Gọi thử router.** Ở dòng **Default Gateway** có một địa chỉ, thường giống 192.168.1.1. Gõ `ping` rồi tới địa chỉ đó, ví dụ:

`ping 192.168.1.1`

- Có dòng `Reply from`: từ máy tới router vẫn thông, lỗi nghiêng về modem hoặc nhà mạng.
- Báo `Request timed out`: lỗi nằm giữa máy và router. Lại gần router thử, hoặc cắm dây mạng.

## Zalo chạy mà trang web không mở: nghi DNS

DNS là nơi đổi tên trang thành địa chỉ số. Nó trục trặc thì ứng dụng đang mở sẵn có khi vẫn nhắn được, còn gõ tên trang thì báo không tìm thấy.

Chạy `ipconfig /flushdns` như trên rồi mở lại trình duyệt. Trước đây bạn từng tự đặt DNS thì trả về chế độ tự động trong phần cài đặt của mạng Wi-Fi đang dùng. Cả nhà cùng bị thì khởi động lại router.

## Wi-Fi công cộng và bước cuối cùng

Ở quán cà phê, sân bay, khách sạn, máy nối Wi-Fi rồi vẫn phải qua trang chào để bấm đồng ý. Trang này không tự hiện thì mở trình duyệt, gõ `www.msftconnecttest.com/connecttest.txt`, địa chỉ Windows dùng để dò mạng, trang chào thường bật ra. Đừng nhập mật khẩu ngân hàng hay email vào trang chào.

Ở nhà mà đã thử hết, Windows còn nút **Đặt lại mạng** (Network reset). Windows 11 để ở **Mạng & Internet > Cài đặt mạng nâng cao**, Windows 10 ở **Mạng & Internet > Trạng thái**.

Nút này gỡ các card mạng, cài lại từ đầu rồi khởi động lại máy. Phần mềm VPN có thể phải cài đặt lại, mật khẩu Wi-Fi có thể phải nhập lại, nên hãy có sẵn mật khẩu trước khi bấm. Máy công ty thì hỏi phòng IT.

## Liên quan gì tới bạn

Lưu sẵn số báo hỏng trong điện thoại, vì mất mạng thì khó tra. Tính tới tháng 1/2027, trang của VNPT ghi số **18001166**, bấm phím 1 để báo hỏng Internet. Trang của FPT Telecom ghi **19006600**, bấm phím 2, cuộc gọi có tính cước. Nhà mạng khác thì xem trên hợp đồng, hóa đơn hoặc ứng dụng của họ.

Khi gọi, nói gọn ba ý: tên người đứng hợp đồng, đèn LOS màu gì, đã khởi động lại modem chưa. Tổng đài khỏi bắt bạn làm lại từ đầu.

Đang cần nộp bài hay gửi hồ sơ gấp thì bật điểm phát sóng từ điện thoại dùng tạm. Nhớ dừng đồng bộ ảnh và cập nhật trên máy tính kẻo hết dung lượng 4G.

## Nguồn

- [Microsoft – Khắc phục sự cố kết nối Wi-Fi trong Windows](https://support.microsoft.com/vi-vn/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows): cách khởi động lại modem, lệnh ipconfig, phép thử ping, địa chỉ 169.254, đặt lại mạng.
- [Microsoft Learn – Network Connectivity Status Indicator FAQ](https://learn.microsoft.com/en-us/windows-server/networking/ncsi/ncsi-frequently-asked-questions): địa chỉ dò mạng, trang chào Wi-Fi công cộng.
- [FPT Telecom – Lỗi LOS trên Wi-Fi](https://fpt.vn/tin-tuc/los-tren-wifi-la-gi-cach-khac-phuc-loi-los-nhanh-nhat-12303.html): ý nghĩa đèn LOS trên modem cáp quang.
- [VNPT – Báo hỏng mạng Internet VNPT](https://vnpt.vn/tu-van/bao-hong-mang-internet-vnpt-huong-dan-va-xu-ly-su-co-nhanh-gon.html): số báo hỏng, thông tin cần chuẩn bị.
- [FPT Telecom – Báo hỏng mạng FPT](https://fpt.vn/tin-tuc/3-cach-bao-hong-mang-fpt-don-gian-de-duoc-ho-tro-24-7-11633.html): số tổng đài FPT.
