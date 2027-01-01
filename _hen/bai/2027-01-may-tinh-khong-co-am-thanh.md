---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Máy tính không có âm thanh: 7 chỗ cần kiểm tra
duong_dan: may-tinh-khong-co-am-thanh
tu_khoa: máy tính không có âm thanh
mo_ta: Máy tính không có âm thanh thì xem 7 chỗ theo thứ tự: nút tắt tiếng, thiết bị phát, dây loa, tai nghe Bluetooth, từng ứng dụng, dịch vụ và driver.
sapo: Máy tính không có âm thanh thường do tiếng đang phát ra nhầm thiết bị. Bấm biểu tượng loa ở góc phải, chọn lại đúng loa hoặc tai nghe, rồi mới tính tới dây cắm và trình điều khiển.
ngay_dang: 2027-01-11
dang_luc: 2027-01-11T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn sửa khi máy tính không có âm thanh
---
## Thử 30 giây để biết máy tính không có âm thanh vì đâu

Mở một video trên YouTube, sau đó bấm vào thanh chỉnh âm lượng ở góc phải màn hình. Bình thường bạn sẽ nghe tiếng "tinh" khi thả chuột.

| Kết quả | Đi tới |
|---|---|
| Không nghe gì cả | Chỗ số 1, lần lượt xuống |
| Nghe "tinh" nhưng video câm | Chỗ số 5 |
| Chỉ tai nghe Bluetooth câm | Chỗ số 4 |
| Biểu tượng loa có dấu X, báo không có thiết bị | Chỗ số 7 |

## Chỗ 1 và 2: nút tắt tiếng và thiết bị phát

**1. Nút tắt tiếng.** Xem biểu tượng loa có gạch chéo không, bấm vào để mở tiếng. Nhiều laptop có phím tắt tiếng riêng trên hàng F. Loa rời thì có thêm núm vặn trên thân loa.

**2. Thiết bị phát.** Đây là chỗ hay sai nhất. Vừa cắm tivi, màn hình rời hoặc tháo tai nghe ra, Windows có thể vẫn gửi tiếng sang thiết bị kia.

- **Windows 11:** bấm biểu tượng loa, rồi bấm nút nhỏ cạnh thanh âm lượng để hiện danh sách. Chọn Speakers hoặc tên loa của bạn.
- **Windows 10:** bấm biểu tượng loa, bấm vào tên thiết bị phía trên thanh âm lượng rồi chọn lại.

Không biết chọn cái nào thì thử từng dòng. Cái tên trùng với tên màn hình là tiếng đang đi qua cáp HDMI, mà nhiều màn hình không có loa.

## Chỗ 3 và 4: dây cắm, tai nghe Bluetooth

### Chỗ 3: dây cắm và cổng

Rút giắc loa hoặc tai nghe ra rồi cắm lại tới khi nghe tiếng tách. Máy bàn có nhiều lỗ tròn, lỗ màu xanh lá thường là đường ra loa, màu hồng là micro. Loa USB thì đổi sang cổng khác.

Với laptop, rút hẳn tai nghe để xem loa trong có kêu không. Cắm tai nghe đó vào điện thoại cũng được, để biết tai nghe còn tốt hay đã hỏng.

### Chỗ 4: tai nghe Bluetooth đã nối mà vẫn câm

1. Vào **Cài đặt > Hệ thống > Âm thanh** (Settings > System > Sound), ở phần **Đầu ra** (Output) chọn đúng tên tai nghe.
2. Không được thì tắt Bluetooth, chờ 10 giây rồi bật lại.
3. Vẫn câm thì gỡ tai nghe khỏi danh sách và ghép lại từ đầu. Windows 11 vào **Cài đặt > Bluetooth & thiết bị**, bấm dấu ba chấm cạnh tên tai nghe, chọn **Xóa thiết bị** (Remove device). Windows 10 vào **Cài đặt > Thiết bị > Bluetooth & thiết bị khác**.

Tai nghe từng ghép với điện thoại có khi tự nối sang đó trước. Tắt Bluetooth trên điện thoại một lát để loại trừ.

## Chỗ 5: chỉ một ứng dụng không có tiếng

Mỗi ứng dụng có âm lượng riêng, thậm chí có thiết bị phát riêng.

- **Windows 11:** vào **Cài đặt > Hệ thống > Âm thanh > Bộ trộn âm lượng** (Volume mixer). Tìm đúng ứng dụng, kéo thanh tiếng lên và xem mục thiết bị đầu ra.
- **Windows 10:** bấm chuột phải vào biểu tượng loa, chọn **Open Volume mixer**.

Ứng dụng phải đang mở và phát tiếng thì mới hiện trong danh sách. Trình duyệt thì xem thêm trên thẻ trang web, bấm chuột phải vào thẻ rồi chọn bỏ tắt tiếng. Còn Zoom, Google Meet, Zalo có mục chọn loa nằm trong phần cài đặt cuộc gọi của chính nó.

## Chỗ 6: hiệu ứng và dịch vụ âm thanh

**Tắt hiệu ứng âm thanh.** Trong **Cài đặt > Hệ thống > Âm thanh**, bấm vào tên loa đang dùng, kéo xuống phần nâng cao, để **Audio enhancements** (Tăng cường âm thanh) ở mức **Off**. Windows 10 thì vào **Properties** của loa, thẻ **Enhancements**, đánh dấu **Disable all enhancements** hoặc **Disable all sound effects**, tùy máy hiện ô nào.

**Khởi động lại dịch vụ.** Nhấn **Windows + R**, gõ `services.msc` rồi Enter. Tìm **Windows Audio**, bấm chuột phải, chọn **Restart**. Làm y vậy với **Windows Audio Endpoint Builder**. Phát lại video để thử.

Bước này có ích khi máy đang nghe bình thường bỗng câm giữa chừng, vì phần lo âm thanh của Windows đã treo.

## Chỗ 7: trình điều khiển âm thanh

Dành cho máy báo "No audio output device is installed", hoặc câm sau khi cập nhật Windows.

1. Mở **Device Manager** (Trình quản lý Thiết bị), bấm mở nhánh **Sound, video and game controllers**.
2. Thiết bị âm thanh đang bị tắt thì bấm chuột phải, chọn **Enable device**.
3. Không thấy thiết bị thì vào **Action > Scan for hardware changes** để máy dò lại.
4. Câm ngay sau lần cập nhật thì mở **Properties > Driver**, bấm **Roll Back Driver** (Quay lui) để về bản cũ.
5. Nút đó mờ thì tải driver âm thanh ở trang hỗ trợ của hãng máy, chọn đúng mã máy và bản Windows, cài rồi khởi động lại.

Đủ bảy chỗ mà loa trong vẫn câm, còn tai nghe thì nghe tốt: loa laptop hoặc dây loa bên trong có thể đã hỏng, cần mở máy. Cả loa lẫn tai nghe đều câm, hãy thử một tai nghe USB. Tai nghe USB kêu tức là đường tiếng trên bo mạch có lỗi. Trong lúc chờ sửa, bạn vẫn dùng tạm được nó.

## Liên quan gì tới bạn

Sắp họp hoặc thi online thì kiểm tra trước 15 phút: nhờ một người gọi thử Zalo trên chính máy đó. Cuộc gọi dùng cả loa lẫn micro, lộ lỗi sớm hơn là mở nhạc nghe thử. Đăng nhập sẵn phòng họp trên điện thoại, máy tính vẫn câm thì chuyển qua đó.

Lớp học hay phòng họp nối tivi qua HDMI thì nhớ hai chiều. Nối vào, chọn tivi làm thiết bị phát. Họp xong rút dây, xem lại tiếng đã về loa máy chưa, người dùng sau khỏi tưởng máy hỏng.

## Nguồn

- [Microsoft – Khắc phục sự cố âm thanh trong Windows](https://support.microsoft.com/vi-vn/windows/hardware/audio/fix-sound-or-audio-problems-in-windows): chọn thiết bị phát, màu giắc cắm, tắt hiệu ứng, quay lui trình điều khiển.
- [Microsoft – Ứng dụng không có tiếng trong khi âm thanh hệ thống vẫn chạy](https://support.microsoft.com/vi-vn/windows/hardware/audio/fix-app-audio-not-working-while-system-sounds-work-in-windows): bộ trộn âm lượng, khởi động lại dịch vụ âm thanh.
- [Microsoft – Bluetooth đã nối nhưng không có âm thanh](https://support.microsoft.com/vi-vn/windows/hardware/bluetooth/fix-bluetooth-connected-but-no-sound-issue-on-windows): chọn đầu ra, ghép lại tai nghe.
- [Microsoft – Thiếu thiết bị đầu ra âm thanh](https://support.microsoft.com/vi-vn/windows/hardware/audio/fix-missing-or-undetected-audio-output-device-in-windows): bật thiết bị, dò lại phần cứng, cài driver của hãng.
