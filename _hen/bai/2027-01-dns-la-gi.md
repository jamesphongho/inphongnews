---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: DNS là gì, đổi DNS có làm mạng nhanh hơn không?
duong_dan: dns-la-gi
tu_khoa: DNS là gì
mo_ta: DNS là gì, đổi sang 1.1.1.1 hay 8.8.8.8 có làm mạng nhanh hơn không? Cách đổi trên Windows 10, 11, cách kiểm tra và cách trả về tự động như cũ.
sapo: DNS là gì? Là danh bạ của internet, đổi tên trang web thành địa chỉ số. Đổi DNS có thể giúp trang bắt đầu mở sớm hơn một chút, còn tốc độ tải phim, tải tệp vẫn theo gói cước.
ngay_dang: 2027-01-18
dang_luc: 2027-01-18T07:00+07:00
anh_alt: Ảnh bìa bài giải thích DNS là gì
---
## DNS là gì?

Bạn nhớ tên "Mẹ", "Anh Ba sửa ống nước" trong điện thoại, chẳng mấy ai nhớ số. Bấm vào tên, máy tra danh bạ ra số rồi mới gọi.

Internet cũng có cuốn danh bạ như vậy, tên là DNS. Bạn gõ inphong.com, máy hỏi DNS xem tên đó ứng với địa chỉ IP nào, nhận được số rồi mới kết nối.

Người giữ danh bạ mặc định là nhà mạng của bạn. Cục Wi-Fi nhận địa chỉ DNS từ nhà mạng và tự đưa cho mọi máy trong nhà, nên bình thường bạn không phải đụng tới. Ngoài nhà mạng còn có danh bạ công cộng miễn phí, hai nơi quen tên là Cloudflare và Google.

## Đổi DNS có làm mạng nhanh hơn không?

Chỉ nhanh ở khúc tra số. Gọi cho ai đó, tra danh bạ nhanh hơn nửa giây thì chuông reo sớm hơn nửa giây, còn cuộc gọi nghe rõ hay rè thì vẫn vậy.

| Việc | Đổi DNS có giúp không? |
|---|---|
| Bấm vào trang, chờ mãi mới bắt đầu hiện | Có thể, nếu DNS đang dùng chậm hoặc quá tải |
| Trang có nhiều quảng cáo, gọi tới nhiều tên miền | Có thể nhanh hơn chút ít |
| Tải phim, tải game | Hầu như không |
| Game bị giật, ping cao | Không. Vào trận rồi thì máy hết cần tra danh bạ |
| Wi-Fi yếu, ở xa cục phát | Không |

Máy còn nhớ sẵn những số vừa tra, gọi là bộ nhớ đệm DNS. Trang bạn vào mỗi ngày thường không phải hỏi lại từ đầu, nên chênh lệch càng khó nhận ra.

Nếu mạng chậm đều cả tải lẫn xem phim, đừng mất công với DNS. Đứng gần cục Wi-Fi hoặc cắm dây rồi so lại.

## Khi nào đổi DNS thật sự có ích?

Rõ nhất là lúc danh bạ của nhà mạng trục trặc. Dấu hiệu: Zalo vẫn nhắn được, vài trang vẫn vào được, nhưng nhiều trang báo không tìm thấy địa chỉ, hoặc trình duyệt hiện lỗi có chữ DNS. Điện thoại tắt Wi-Fi, chuyển sang 4G thì vào bình thường.

Lý do khác là muốn có bộ lọc. Cloudflare có bộ số riêng chặn trang chứa mã độc, và một bộ chặn thêm nội dung người lớn, hợp với máy của trẻ con:

| Nơi cấp | DNS chính | DNS phụ |
|---|---|---|
| Cloudflare, loại thường | 1.1.1.1 | 1.0.0.1 |
| Cloudflare, chặn mã độc | 1.1.1.2 | 1.0.0.2 |
| Cloudflare, chặn mã độc và nội dung người lớn | 1.1.1.3 | 1.0.0.3 |
| Google | 8.8.8.8 | 8.8.4.4 |

Nhập cả hai số của cùng một hàng. Trộn hai loại thì máy có thể hỏi bên không lọc, bộ lọc thành vô ích.

## Cách đổi DNS trên Windows

Máy công ty, trường học thì hỏi người quản trị trước. Nhiều nơi dùng DNS riêng, đổi đi là không vào được máy chủ nội bộ.

**Trước tiên, ghi lại cài đặt đang có.** Chụp màn hình là nhanh nhất.

**Windows 11:**

1. Mở **Cài đặt > Mạng & internet** (Settings > Network & internet), chọn **Wi-Fi** hoặc **Ethernet** đang dùng. Với Wi-Fi, bấm tiếp vào phần thuộc tính của mạng đang nối.
2. Kéo xuống dòng **DNS server assignment**, bản tiếng Việt là dòng nói về gán máy chủ DNS. Bấm **Chỉnh sửa** (Edit) bên cạnh.
3. Đổi **Tự động (DHCP)** thành **Thủ công** (Manual).
4. Bật **IPv4**, nhập số chính vào ô **DNS ưa thích** (Preferred DNS), số phụ vào ô **DNS thay thế** (Alternate DNS).
5. Bấm **Lưu** (Save).

**Windows 10:**

1. Vào **Cài đặt > Mạng & Internet > Thay đổi tùy chọn bộ điều hợp** (Change adapter options).
2. Bấm chuột phải vào mạng đang dùng, chọn **Thuộc tính** (Properties).
3. Chọn dòng **Internet Protocol Version 4**, bấm **Thuộc tính**.
4. Chọn dòng tự nhập địa chỉ máy chủ DNS (**Use the following DNS server addresses**), nhập hai số rồi bấm **OK**.

Các bước trên chỉ đổi IPv4. Mạng nhà có IPv6 thì máy vẫn có thể hỏi DNS cũ qua đường IPv6. Muốn đổi luôn, làm tương tự ở phần IPv6 với dãy số lấy trên trang của Cloudflare hoặc Google.

## Kiểm tra và trả về như cũ

Mở Command Prompt, gõ lệnh này rồi tìm dòng DNS Servers xem có đúng số vừa nhập không:

`ipconfig /all`

Muốn máy quên những số đã tra trước đó, gõ thêm:

`ipconfig /flushdns`

Đổi xong mà mất mạng, hoặc không thấy khác gì, thì trả về tự động:

- **Windows 11:** vào lại dòng DNS server assignment, bấm **Chỉnh sửa**, chọn **Tự động (DHCP)**, bấm **Lưu**.
- **Windows 10:** vào lại mục IPv4, chọn dòng tự động lấy địa chỉ máy chủ DNS (**Obtain DNS server address automatically**), bấm **OK**.

Tấm ảnh chụp lúc đầu cho thấy máy vốn đã có số DNS đặt tay thì nhập lại đúng số đó, đừng chọn tự động. Có đổi cả phần IPv6 thì trả IPv6 về luôn.

Trả về rồi vẫn không vào được mạng thì lỗi nằm ở chỗ khác. Khởi động lại cục mạng, rồi gọi nhà mạng.

## Liên quan gì tới bạn

Hay mang laptop ra quán, sân bay, khách sạn thì coi chừng một chuyện: nơi bắt đăng nhập qua trang chào có thể không hiện trang đó khi máy đặt DNS thủ công. Cloudflare có nhắc trường hợp này. Trả về tự động, đăng nhập Wi-Fi xong rồi đổi lại.

Người giữ danh bạ biết bạn tra những tên nào. Vì vậy chỉ nhập số lấy từ trang chính thức của nơi cấp, đừng nhập dãy DNS lạ ai đó gửi kèm lời hứa "tăng tốc mạng". Danh bạ giả có thể chỉ bạn tới trang ngân hàng giả.

Nhà có trẻ nhỏ, đặt bộ 1.1.1.3 trên máy của con là một lớp lọc không tốn tiền. Nhớ đổi cả phần IPv6, bỏ sót thì máy còn đường đi vòng qua bộ lọc. Nó lọt lưới được, nên vẫn cần người lớn ngồi cạnh.

## Nguồn

- [Cloudflare – What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/): DNS như danh bạ, bộ nhớ đệm ở trình duyệt và hệ điều hành.
- [Cloudflare – Set up 1.1.1.1 on Windows](https://developers.cloudflare.com/1.1.1.1/setup/windows/): các bộ số, bước đổi trên Windows 10 và 11, lưu ý Wi-Fi công cộng.
- [Google – Bắt đầu dùng Google Public DNS](https://developers.google.com/speed/public-dns/docs/using): số 8.8.8.8, 8.8.4.4, lời dặn ghi lại cài đặt cũ.
- [Google – Lợi ích về hiệu suất của Public DNS](https://developers.google.com/speed/public-dns/docs/performance): vì sao tra DNS chậm làm trang mở chậm.
- [Google – Câu hỏi thường gặp về Public DNS](https://developers.google.com/speed/public-dns/faq): trộn nhiều DNS thì chỉ được mức lọc của bên yếu nhất.
- [Microsoft – Cài đặt mạng và tác vụ thiết yếu trong Windows](https://support.microsoft.com/vi-vn/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows): chế độ Tự động (DHCP) và Thủ công, tên các ô nhập DNS.
- [Microsoft Learn – ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig): lệnh `/all` và `/flushdns`.
