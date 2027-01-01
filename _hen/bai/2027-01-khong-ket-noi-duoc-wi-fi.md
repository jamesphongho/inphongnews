---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Máy tính không kết nối được Wi-Fi: sửa theo thứ tự nào?
duong_dan: khong-ket-noi-duoc-wi-fi
tu_khoa: máy tính không kết nối được Wi-Fi
mo_ta: Máy tính không kết nối được Wi-Fi thì thử điện thoại trước để biết lỗi ở máy hay cục phát, rồi sửa theo ba ca: mất nút, không thấy tên, sai mật khẩu.
sapo: Khi máy tính không kết nối được Wi-Fi, lấy điện thoại bắt thử đúng mạng đó. Điện thoại vào được thì lỗi ở máy tính, sửa từ chế độ máy bay tới trình điều khiển. Không vào được thì khởi động lại cục phát.
ngay_dang: 2027-01-05
dang_luc: 2027-01-05T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn sửa khi máy tính không kết nối được Wi-Fi
---
## Máy tính không kết nối được Wi-Fi: lỗi ở máy hay cục phát?

Dùng điện thoại thử trước, chưa vội vào cài đặt. Tắt 4G/5G rồi cho điện thoại nối vào cùng tên Wi-Fi.

| Điện thoại | Máy tính | Chỗ cần xem |
|---|---|---|
| Vào được | Không có nút Wi-Fi | Ca 1: card Wi-Fi trong máy |
| Vào được | Có nút nhưng không thấy tên mạng nhà mình | Ca 2: băng tần, khoảng cách |
| Vào được | Thấy tên, bấm vào báo không kết nối được | Ca 3: thông tin mạng đã lưu |
| Không vào được | Không vào được | Cục phát hoặc đường mạng |

Cả hai đều không vào được thì rút điện cục phát, chờ ít nhất 30 giây rồi cắm lại. Đợi vài phút cho đèn ổn định và thử lần nữa. Mọi người trong nhà sẽ mất mạng trong lúc này.

Máy đã báo "Đã kết nối" nhưng không mở được trang nào là lỗi khác, nằm ở đường Internet hoặc địa chỉ mạng. Các bước ở đây dành cho máy chưa bắt được sóng.

## Hai chỗ xem trước khi sửa sâu

1. Bấm cụm biểu tượng mạng, loa, pin ở góc phải thanh tác vụ. Xem nút **Wi-Fi** đã bật chưa.
2. Vào **Cài đặt > Mạng & Internet > Chế độ máy bay** (Settings > Network & internet > Airplane mode), chắc chắn mục này đang tắt.

Laptop đời cũ còn có công tắc gạt bên hông, hoặc phím có hình cột sóng bấm kèm phím **Fn**. Lỡ tay chạm phải là mất sóng ngay.

Xong hai bước trên thì khởi động lại máy bằng **Restart**. Nhiều ca chỉ cần vậy là bắt lại được.

## Ca 1: mất luôn nút Wi-Fi

Windows không thấy card Wi-Fi, hoặc thấy mà card đang bị tắt.

1. Bấm chuột phải vào nút **Start**, chọn **Device Manager** (Trình quản lý Thiết bị).
2. Mở nhánh **Network adapters** (Bộ điều hợp mạng), tìm dòng có chữ Wi-Fi hoặc Wireless.
3. Dòng đó có mũi tên chỉ xuống thì bấm chuột phải, chọn **Enable device** (Bật thiết bị).
4. Nhấn **Windows + R**, gõ `services.msc`, nhấn Enter. Tìm **WLAN AutoConfig**, bấm chuột phải, chọn **Restart**.

Nút Wi-Fi hiện lại là xong. Nếu lỗi bắt đầu sau một lần cập nhật, bạn có thể gỡ trình điều khiển (driver) để Windows cài lại.

> Trước khi gỡ, tải sẵn driver Wi-Fi từ trang hỗ trợ của hãng máy, đúng mã máy, rồi chép vào USB. Gỡ xong mà Windows không tự cài thì bạn còn bản này, vì lúc đó máy không có mạng để tải.

Bấm chuột phải vào card Wi-Fi, chọn **Uninstall device** (Gỡ cài đặt thiết bị). Có ô **Attempt to remove the driver for this device** thì đánh dấu để bỏ luôn bản đang lỗi, bấm **Uninstall** rồi khởi động lại máy. Nhánh Network adapters không có dòng Wi-Fi nào, cài driver đúng của hãng cũng không hiện, thì card có thể lỏng hoặc hỏng. Chỗ này cần thợ mở máy.

Máy tính bàn thì nên nhớ thêm một chuyện. Nhiều bộ máy lắp sẵn không có card Wi-Fi, chỉ có cổng cắm dây mạng. Không thấy nút Wi-Fi từ ngày mua về là bình thường.

## Ca 2: thấy mạng hàng xóm mà không thấy mạng nhà mình

Cục phát đời mới thường phát hai băng tần, 2,4 GHz đi xa hơn còn 5 GHz nhanh hơn nhưng yếu đi khi qua tường. Cách tìm ra lỗi:

- Mang máy lại gần cục phát, cách vài mét. Thấy tên mạng thì do sóng yếu ở chỗ ngồi cũ.
- Danh sách có hai tên gần giống nhau, ví dụ thêm đuôi "5G", thì thử tên còn lại.
- Gõ lệnh dưới đây trong Command Prompt để xem máy bắt được loại sóng nào:

`netsh wlan show drivers`

Tìm dòng **Radio types supported**. Chỉ có 802.11b, g, n mà không có 802.11a, ac hay ax thì khả năng cao máy chỉ bắt được 2,4 GHz. Bạn cần bật băng tần 2,4 GHz trên cục phát, hoặc nhờ nhà mạng bật giúp.

Điện thoại phát được Wi-Fi để thử chéo. Máy tính bắt được sóng điện thoại mà vẫn không thấy mạng nhà thì card vẫn tốt, phần cần chỉnh nằm ở cục phát.

## Ca 3: thấy tên mạng nhưng bấm vào là lỗi

Hay gặp sau khi đổi mật khẩu hoặc đổi cục phát mà giữ tên cũ. Máy vẫn đem mật khẩu đã lưu ra dùng. Bấm quên mạng là mật khẩu cũ bị xóa khỏi máy, nên hỏi sẵn mật khẩu đúng rồi mới làm.

1. Vào **Cài đặt > Mạng & Internet > Wi-Fi > Quản lý các mạng đã biết** (Manage known networks).
2. Chọn đúng tên mạng, bấm **Forget** (Quên).
3. Chọn lại mạng đó, gõ mật khẩu từ đầu. Bấm hình con mắt để nhìn rõ chữ hoa, chữ thường, và để ý bộ gõ tiếng Việt có đang biến chữ thành có dấu không.

## Đặt lại mạng: để sau cùng

Các cách trên không ăn thì dùng **Network reset** (Đặt lại mạng). Trước khi bấm, ghi lại mật khẩu Wi-Fi và thông tin VPN, vì máy gỡ hết card mạng, khởi động lại rồi trả cài đặt về ban đầu. Phần mềm VPN có thể phải cài và thiết lập lại.

- **Windows 11:** Cài đặt > Mạng & Internet > Cài đặt mạng nâng cao > Đặt lại mạng.
- **Windows 10:** Cài đặt > Mạng & Internet > Trạng thái > Đặt lại mạng.

Bấm **Reset now**, chọn **Yes** và chờ máy khởi động lại. Vẫn không bắt được mạng nào, kể cả sóng điện thoại, thì dừng ở đây và nhờ thợ kiểm tra card.

## Liên quan gì tới bạn

Đang cần gửi bài hay họp gấp thì đừng ngồi sửa vội. Cắm cáp USB nối điện thoại Android với máy tính, bật **Chia sẻ Internet qua USB** trong phần điểm phát sóng. Cách này không cần card Wi-Fi, nên vừa có mạng làm việc vừa tải được driver. Nhớ xem gói 4G/5G còn bao nhiêu dung lượng.

Khi gọi tổng đài nhà mạng, nói luôn một câu: "điện thoại vào được, máy tính không thấy tên mạng 5G". Nhân viên sẽ biết cần kiểm tra băng tần, đỡ phải bắt đầu lại từ chuyện rút điện.

## Nguồn

- [Microsoft – Khắc phục sự cố kết nối Wi-Fi trong Windows](https://support.microsoft.com/vi-vn/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows): chế độ máy bay, quên mạng, bật card, WLAN AutoConfig, gỡ driver, đặt lại mạng, thời gian rút điện cục phát.
- [Google – Chia sẻ kết nối di động trên Android](https://support.google.com/android/answer/9059108?hl=vi): chia sẻ Internet qua cáp USB và qua Wi-Fi.
- [Microsoft Learn – netsh wlan](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-wlan): lệnh xem loại sóng mà card Wi-Fi hỗ trợ.
