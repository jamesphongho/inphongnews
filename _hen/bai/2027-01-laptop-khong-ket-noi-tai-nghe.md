---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Laptop không kết nối được tai nghe Bluetooth: cách sửa
duong_dan: laptop-khong-ket-noi-tai-nghe
tu_khoa: laptop không kết nối được tai nghe Bluetooth
mo_ta: Laptop không kết nối được tai nghe Bluetooth thì đưa tai nghe về chế độ ghép nối, xóa thiết bị rồi ghép lại. Kèm cách sửa khi mất nút hoặc không có tiếng.
sapo: Laptop không kết nối được tai nghe Bluetooth thường do tai nghe chưa vào chế độ ghép nối hoặc đang bám vào điện thoại. Tắt Bluetooth trên điện thoại, xóa tai nghe khỏi laptop rồi ghép lại từ đầu.
ngay_dang: 2027-01-03
dang_luc: 2027-01-03T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn sửa lỗi laptop không kết nối được tai nghe Bluetooth
---
## Laptop không kết nối được tai nghe Bluetooth: bạn gặp ca nào?

Cùng là "không kết nối được" nhưng có bốn ca, mỗi ca sửa một kiểu. Mở phần Bluetooth trên máy rồi so với bảng:

- **Windows 11:** **Cài đặt** (Settings) > **Bluetooth & thiết bị** (Bluetooth & devices).
- **Windows 10:** **Cài đặt** > **Thiết bị** (Devices) > **Bluetooth & các thiết bị khác**.

| Bạn thấy gì | Nguyên nhân hay gặp | Làm ở mục |
|---|---|---|
| Tìm mãi không ra tên tai nghe | Tai nghe chưa ở chế độ ghép nối, hoặc đang nối với điện thoại | Bước 1 |
| Có tên trong danh sách, bấm kết nối thì báo lỗi | Lần ghép cũ bị hỏng | Bước 2 |
| Mất luôn nút Bluetooth, hoặc nút mờ đi | Lỗi driver hoặc phần cứng Bluetooth | Mục "Mất nút Bluetooth" |
| Báo đã kết nối mà im re | Windows đang phát tiếng ra loa khác | Mục "Nối rồi mà không có tiếng" |

## Bước 1: đưa tai nghe về chế độ ghép nối

Bật tai nghe lên chưa đủ. Lúc bật, nhiều tai nghe tự tìm về máy đã nối lần trước, thường là điện thoại của bạn, nên laptop không thấy nó.

1. Tắt Bluetooth trên điện thoại và máy tính bảng ở gần đó.
2. Sạc tai nghe. Microsoft lưu ý có thiết bị pin yếu thì không vào được chế độ ghép nối, và khuyên cứ cắm sạc trong lúc ghép nếu là tai nghe sạc được.
3. Bật chế độ ghép nối (pairing mode). Loại chụp tai thường phải giữ nút nguồn hoặc nút Bluetooth vài giây, loại nhét tai thường giữ nút trên hộp sạc. Mỗi hãng một khác, xem tờ hướng dẫn hoặc trang của hãng.
4. Trên laptop, bấm **Thêm thiết bị** (Add device) > **Bluetooth**, rồi chọn tên tai nghe. Windows 10 ghi nút này là **Thêm Bluetooth hoặc thiết bị khác**.

Tên tai nghe hiện ra và báo đã kết nối là xong. Từ lần sau nó tự nối khi hai máy ở gần nhau và cùng bật Bluetooth.

Vẫn không thấy tên trên Windows 11 thì vào **Bluetooth & thiết bị > Thiết bị**, tìm dòng **Khám phá thiết bị Bluetooth** (Bluetooth devices discovery), đổi từ Mặc định sang **Nâng cao** (Advanced) rồi tìm lại.

## Bước 2: xóa tai nghe rồi ghép lại

Khi ghép đôi, hai bên lưu thông tin của nhau. Một bên bị đặt lại mà bên kia còn giữ bản cũ thì bấm kết nối bao nhiêu lần cũng trượt.

1. Trong danh sách thiết bị, bấm dấu ba chấm cạnh tên tai nghe, chọn **Xóa thiết bị** (Remove device). Windows 10 thì bấm vào tên rồi chọn **Xóa thiết bị**.
2. Tắt nút Bluetooth của laptop, chờ 10 giây, bật lại.
3. Cho tai nghe vào chế độ ghép nối và làm lại như Bước 1.
4. Chưa được thì khởi động lại laptop và thử thêm một lần.

Trên Windows 11 còn có công cụ tự dò lỗi: **Cài đặt > Hệ thống > Khắc phục sự cố > Trình khắc phục sự cố khác** (Other troubleshooters), bấm **Chạy** ở dòng Bluetooth.

## Mất nút Bluetooth thì làm gì?

1. Nhấn **Windows + A**, xem chế độ máy bay có đang bật không. Bật thì tắt đi.
2. Tắt hẳn máy: giữ phím **Shift**, bấm **Start > Nguồn > Tắt máy** (Shut down). Chờ 1 phút rồi mở lại. Nhớ lưu việc đang làm trước khi tắt.
3. Bấm chuột phải vào nút Start, mở **Trình quản lý Thiết bị** (Device Manager), mở mục **Bluetooth**. Bấm chuột phải vào dòng có chữ Bluetooth hoặc Radio, chọn **Cập nhật trình điều khiển** (Update driver) và để máy tự tìm.
4. Máy không tìm ra bản mới thì vào trang hỗ trợ của hãng laptop, tra đúng mã máy và tải driver Bluetooth ở đó. Đừng tải từ các trang "driver tổng hợp".

Trong Trình quản lý Thiết bị không có mục Bluetooth nào thì có thể máy bạn vốn không có Bluetooth, nhất là máy bàn. Xem lại cấu hình máy. Cắm một USB Bluetooth là dùng được, không phải đổi máy.

## Nối rồi mà không có tiếng thì sao?

Bấm biểu tượng loa ở góc phải thanh tác vụ và chọn đúng tên tai nghe làm nơi phát. Hoặc vào **Cài đặt > Hệ thống > Âm thanh** (Sound), xem mục **Đầu ra** (Output).

Riêng cuộc gọi thì Zalo, Zoom, Google Meet có phần chọn loa và micro của riêng chúng. YouTube nghe được mà vào họp lại im thì sửa trong cài đặt âm thanh của ứng dụng họp.

Tiếng giật, lúc có lúc không thì đưa tai nghe lại gần máy và rút thử thiết bị đang cắm ở cổng USB 3.0. Microsoft cho biết đồ USB chống nhiễu kém có thể làm nhiễu Bluetooth.

## Khi nào nên đem máy đi sửa?

Thử một phép loại trừ trước. Lấy tai nghe nối với điện thoại, rồi lấy laptop nối với một món Bluetooth khác như chuột hoặc loa.

- Tai nghe nối điện thoại cũng không được: hỏng ở tai nghe, hỏi nơi bán để bảo hành.
- Laptop không nối được món nào dù đã cập nhật driver: lỗi ở laptop, lúc này mới nên đem máy đi kiểm tra card Wi-Fi và Bluetooth.

## Liên quan gì tới bạn

Cảnh hay gặp nhất là sát giờ học online mới phát hiện tai nghe không vào máy. Bạn có thể tránh bằng hai việc nhỏ:

- Tai nghe dùng chung cho điện thoại và laptop thì tắt Bluetooth của điện thoại trước khi mở laptop. Nếu không, cuộc gọi Zalo đến giữa buổi cũng có thể kéo tai nghe về phía điện thoại.
- Để sẵn một tai nghe dây trong cặp. Còn 5 phút nữa vào lớp thì cắm dây cho kịp, học xong hãy ngồi sửa Bluetooth.

## Nguồn

- [Microsoft – Khắc phục sự cố Bluetooth không kết nối trong Windows](https://support.microsoft.com/vi-vn/windows/hardware/bluetooth/troubleshoot-bluetooth-not-connecting-in-windows): xóa và thêm lại thiết bị, pin yếu, tắt bật Bluetooth 10 giây.
- [Microsoft – Ghép nối thiết bị Bluetooth trong Windows](https://support.microsoft.com/vi-vn/windows/hardware/bluetooth/pair-a-bluetooth-device-in-windows): các bước ghép trên Windows 10 và 11, dùng USB Bluetooth.
- [Microsoft – Khắc phục lỗi Bluetooth biến mất trong Windows](https://support.microsoft.com/vi-vn/windows/hardware/bluetooth/fix-bluetooth-disappeared-in-windows): tắt hẳn máy bằng phím Shift, chế độ máy bay, cập nhật driver.
- [Microsoft – Khắc phục sự cố kết nối Bluetooth nhưng không có âm thanh](https://support.microsoft.com/vi-vn/windows/hardware/bluetooth/fix-bluetooth-connected-but-no-sound-issue-on-windows): chọn đúng nơi phát tiếng.
- [Microsoft – Khắc phục sự cố Bluetooth trong Windows](https://support.microsoft.com/vi-vn/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows): chế độ khám phá Nâng cao, trình khắc phục sự cố, nhiễu từ cổng USB 3.0.
