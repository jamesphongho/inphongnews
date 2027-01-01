---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Máy in không in được: cách gỡ lệnh in kẹt và máy offline
duong_dan: may-in-khong-in-duoc
tu_khoa: máy in không in được
mo_ta: Máy in không in được dù trước đó vẫn chạy? Cách xóa lệnh in kẹt, khởi động lại Print Spooler, đưa máy in offline về online, và ca chỉ Word không in.
sapo: Máy in không in được thì tắt máy in, rút điện 30 giây rồi bật lại, sau đó mở hàng đợi và hủy hết lệnh cũ. Lệnh không chịu mất thì khởi động lại dịch vụ Print Spooler.
ngay_dang: 2027-01-23
dang_luc: 2027-01-23T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn xử lý khi máy in không in được
---
## Máy in không in được: lỗi ở máy in hay máy tính?

Ngừng bấm in thêm đã. Mỗi lần bấm là thêm một lệnh xếp hàng, lát nữa máy chạy lại sẽ nhả ra cả chục bản giống nhau.

Đặt một tờ giấy lên mặt kính rồi bấm nút Copy trên máy in. Máy không có chức năng này thì in trang kiểm tra từ bảng nút của nó.

- **Copy không được:** lỗi ở máy in. Xem hết giấy, kẹt giấy, nắp chưa đóng khít, hết mực, đèn đỏ báo gì.
- **Copy được:** máy in còn tốt, lỗi ở đường nối hoặc ở Windows. Làm tiếp các phần dưới.

| Trên máy tính thấy | Xem phần |
|---|---|
| Lệnh nằm mãi trong danh sách, hủy không đi | Gỡ lệnh in kẹt |
| Máy in ghi Offline (Ngoại tuyến) | Máy báo offline |
| Notepad in được, Word hay Excel thì không | Chỉ một ứng dụng |
| Báo đã in xong mà không có giấy ra | Xem có đang chọn nhầm máy in không |

## Gỡ lệnh in kẹt

Lệnh in đi qua một dịch vụ của Windows tên **Print Spooler** rồi mới tới máy in. Một lệnh hỏng nằm đầu hàng thì các lệnh sau đều phải chờ.

**Cách 1: hủy trong hàng đợi.**

1. Tắt máy in, rút điện, chờ 30 giây.
2. Windows 11 vào **Cài đặt > Bluetooth & thiết bị > Máy in & máy quét** (Printers & scanners). Windows 10 vào **Cài đặt > Thiết bị > Máy in & máy quét**.
3. Chọn máy in, bấm **Open print queue** (Mở hàng đợi in), Windows 10 ghi là **Open queue**.
4. Bấm chuột phải từng lệnh, chọn **Cancel** (Hủy).
5. Danh sách trống thì cắm điện, bật máy in, in thử một trang.

**Cách 2: khởi động lại dịch vụ in.** Nhấn **Windows + R**, gõ `services.msc`, nhấn Enter. Tìm **Print Spooler**, bấm chuột phải, chọn **Restart**. Mở lại hàng đợi, lệnh nào còn nằm đó thì hủy thêm lần nữa.

**Cách 3: dọn thư mục chờ in.** Chỉ làm khi hai cách trên không ăn.

> Cách này xóa mọi lệnh đang chờ của tất cả máy in trên máy tính đó. File gốc của bạn vẫn còn, nhưng phải bấm in lại. Chỉ xóa bên trong thư mục PRINTERS, đừng đụng thư mục khác của Windows.

1. Trong cửa sổ Services, bấm chuột phải vào Print Spooler, chọn **Stop** (Dừng).
2. Mở File Explorer, dán `C:\Windows\System32\spool\PRINTERS` vào thanh địa chỉ. Máy hỏi quyền thì bấm **Continue**.
3. Xóa các tệp trong đó, giữ nguyên thư mục.
4. Quay lại Services, bấm chuột phải vào Print Spooler, chọn **Start**. Quên bước này là máy không in được gì.
5. Tắt máy in ít nhất 60 giây rồi bật lên, khởi động lại máy tính, in thử.

## Máy báo offline dù đang bật

Offline nghĩa là Windows gửi lệnh mà không thấy máy in trả lời.

**Máy in cắm USB:** rút cáp hai đầu, cắm lại thẳng vào máy tính, bỏ bộ chia USB. Thử thêm một cổng khác.

**Máy in Wi-Fi:** xem tên mạng trên màn hình máy in, hoặc trong tờ thông tin mạng mà máy in ra được. Tên đó phải trùng với mạng máy tính đang dùng. Nhà mới đổi cục phát hoặc đổi mật khẩu là máy in rớt mạng ngay, vì nó không tự biết mật khẩu mới.

Đường nối đã tốt mà vẫn offline thì xem ba chỗ này:

- **Chế độ ngoại tuyến:** ở Windows 10, trong cửa sổ hàng đợi, mở menu **Printer** và bỏ dấu ở **Use Printer Offline** và **Pause Printing**.
- **Nhầm máy in mặc định:** chọn đúng máy, bấm **Set as default** (Đặt làm mặc định). Windows 10 đặt nút này trong menu **Printer** của cửa sổ hàng đợi. Không thấy nút này thì tắt mục **Let Windows manage my default printer** trước.
- **Trùng tên:** danh sách có hai máy gần giống nhau, ví dụ một dòng có thêm "Copy 1". Thử in sang dòng kia, dòng cũ có thể đang trỏ vào cổng không còn dùng.

Vẫn offline thì gỡ máy in (**Remove**) rồi thêm lại bằng **Add device** (Windows 10: **Remove device**, sau đó **Add a printer or scanner**). Bước này làm mất cài đặt riêng như khổ giấy, in hai mặt, nên chụp lại trước khi gỡ.

## Chỉ Word, Excel hoặc PDF không in

In thử từ Notepad. Ra giấy nghĩa là máy in và Windows đều ổn.

1. Trong ứng dụng, nhấn **Ctrl + P** và nhìn tên máy in. Nếu là **Microsoft Print to PDF** hay OneNote thì lệnh đang biến thành tệp, không ra giấy.
2. Xem khổ giấy. File để khổ Letter mà khay đang đặt A4, nhiều máy sẽ đứng chờ bạn đổi giấy.
3. Mở một file khác cùng loại. Chỉ một file bị thì lưu nó thành PDF rồi in từ PDF.
4. Mọi file Word đều bị thì vào **Cài đặt > Ứng dụng > Ứng dụng đã cài đặt**, tìm Microsoft 365, mở tùy chọn nâng cao và chọn **Quick Repair**. Windows 10 thì bấm **Modify** rồi mới thấy mục này. Chưa được thì chạy tiếp **Online Repair**, lúc đó máy phải có mạng.

## Khi nào dừng lại?

Làm hết mà lệnh vừa gửi lại kẹt tiếp, dịch vụ Print Spooler cứ tự tắt, thì driver máy in có thể đã hỏng. Gỡ máy in, tải driver đúng mã máy từ trang của hãng rồi cài mới. Còn nếu ngay nút Copy cũng không chạy, máy kêu rắc hoặc kẹt giấy liên tục, đó là việc của thợ máy in. Đừng kéo mạnh giấy ngược chiều cuốn.

## Liên quan gì tới bạn

Ở nhiều văn phòng nhỏ, máy in cắm vào một máy tính, thường là máy kế toán, rồi chia sẻ cho cả phòng. Máy kế toán tắt hoặc ngủ thì mọi người đều thấy offline. Lệnh kẹt cũng nằm trên máy đó. Cần sửa thì sửa ở máy đó, sửa trên máy mình không có tác dụng. Hỏi qua một tiếng trước khi dọn hàng đợi, vì có thể xóa luôn bản in của người khác.

Gấp quá thì lưu file thành PDF rồi gửi sang máy khác để in. PDF giữ nguyên phông và căn lề, còn gửi file Word sang máy lạ hay bị nhảy dòng, rất phiền với hợp đồng hoặc đơn từ đã canh sẵn trang.

## Nguồn

- [Microsoft – Lệnh in bị kẹt trong hàng đợi](https://support.microsoft.com/vi-vn/windows/hardware/printer/fix-print-job-stuck-in-queue-errors-in-windows): hủy lệnh, khởi động lại và dọn Print Spooler.
- [Microsoft – Khắc phục sự cố máy in ngoại tuyến](https://support.microsoft.com/vi-vn/windows/hardware/printer/troubleshooting-offline-printer-problems-in-windows): máy in mặc định, Use Printer Offline, gỡ và thêm lại.
- [Microsoft – Sự cố in trong Word, Excel hoặc ứng dụng khác](https://support.microsoft.com/vi-vn/windows/hardware/printer/fix-printing-problems-in-word-excel-or-other-apps): thử ứng dụng khác, kiểm tra khổ giấy, Quick Repair.
- [Microsoft – Fix printer connection and printing problems](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows): kiểm tra cáp, mạng, giấy, mực, nắp máy.
