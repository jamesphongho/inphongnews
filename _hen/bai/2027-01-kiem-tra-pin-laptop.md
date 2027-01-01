---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách kiểm tra pin laptop bị chai bằng lệnh có sẵn
duong_dan: kiem-tra-pin-laptop
tu_khoa: kiểm tra pin laptop
mo_ta: Cách kiểm tra pin laptop bị chai bằng lệnh powercfg có sẵn trong Windows, cách đọc hai con số dung lượng, bảng tự tính và dấu hiệu phải ngừng dùng pin.
sapo: Để kiểm tra pin laptop, mở Command Prompt, gõ powercfg /batteryreport rồi nhấn Enter. Trong báo cáo, lấy Full charge capacity chia cho Design capacity là biết pin còn giữ được bao nhiêu phần trăm.
ngay_dang: 2027-01-13
dang_luc: 2027-01-13T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn kiểm tra pin laptop bị chai
---
## Cách kiểm tra pin laptop bằng lệnh powercfg

Lệnh này có sẵn trong Windows 10 và 11. Nó chỉ tạo một tệp báo cáo, không đổi cài đặt nào của máy.

1. Bấm **Start**, gõ `cmd`.
2. Bấm chuột phải vào **Command Prompt** (Dấu nhắc Lệnh), chọn **Run as administrator**, rồi bấm **Yes**.
3. Gõ dòng dưới và nhấn Enter:

`powercfg /batteryreport`

4. Máy báo đã lưu xong kèm đường dẫn tới tệp `battery-report.html`. Mở File Explorer, tới đúng thư mục đó, bấm đúp vào tệp để xem bằng trình duyệt.

Không tìm ra tệp thì gõ lại lệnh và tự chọn chỗ lưu, ví dụ ổ D. Máy chỉ có ổ C thì đổi thành một thư mục có sẵn trên ổ C:

`powercfg /batteryreport /output "D:\pin.html"`

## Đọc báo cáo thế nào để biết pin chai?

Báo cáo viết bằng tiếng Anh. Bạn chỉ cần kéo tới mục **Installed batteries** và tìm hai dòng:

- **Design capacity**: dung lượng lúc pin còn mới.
- **Full charge capacity**: dung lượng pin chứa được khi sạc đầy hiện giờ.

Lấy số dưới chia số trên rồi nhân 100. Ví dụ tự đặt với pin 50.000 mWh:

| Full charge capacity | Phép tính | Pin còn | Từng dùng 5 giờ, nay khoảng |
|---|---|---|---|
| 45.000 mWh | 45.000 : 50.000 | 90% | 4 giờ 30 phút |
| 40.000 mWh | 40.000 : 50.000 | 80% | 4 giờ |
| 30.000 mWh | 30.000 : 50.000 | 60% | 3 giờ |
| 20.000 mWh | 20.000 : 50.000 | 40% | 2 giờ |

Cột cuối chỉ là ước tính khi bạn dùng máy y như trước. Mở game hay để màn hình sáng hơn thì giờ dùng ngắn đi, dù pin không chai thêm.

Máy mới có khi ra hơn 100%, vì pin thật chứa nhiều hơn số hãng ghi một chút. Đó là chuyện bình thường.

Số **Cycle count** là số vòng sạc đã qua. Một số máy để trống dòng này, đó không phải là lỗi pin.

## Chai bao nhiêu thì nên thay?

Không có một con số đúng cho mọi người. Hãy xét theo việc bạn cần:

- Máy cắm điện cả ngày ở bàn, pin còn 60% vẫn dùng bình thường.
- Hay mang máy đi học, đi gặp khách mà pin không đủ một buổi thì nên thay, dù báo cáo còn 70%.
- Pin đang 30% mà máy tắt phụt thì nên đem đi kiểm tra. Con số phần trăm trên màn hình lúc này không còn đáng tin.

Pin lithium-ion giảm dần sức chứa theo số lần sạc và xả, nên laptop vài năm tuổi không thể giữ 100% như lúc mua.

## Dấu hiệu nào phải ngừng dùng ngay?

Pin phồng. Bạn có thể nhận ra khi bàn di chuột bị đội lên, nắp đáy hở mép, hoặc đặt máy lên bàn thấy bập bênh.

Microsoft khuyên ngừng dùng máy ngay khi pin nở ra ngoài vỏ, không ép, không chọc thủng. Rút sạc, tắt máy, đem tới nơi sửa. Đừng cố ấn nắp đáy xuống cho khít.

## Báo cáo trống hoặc số lạ thì sao?

- **Ghi "No batteries are currently installed":** Windows không thấy pin. Máy tính bàn hiện dòng này là đúng. Laptop mà hiện thì tắt máy, rút sạc rồi bật lại. Vẫn vậy thì cần thợ xem cáp pin.
- **Hai con số bằng hệt nhau trên máy đã cũ:** có thể pin báo sai. Thử bằng cách tính giờ: sạc đầy, rút điện, làm việc như thường và ghi xem được bao lâu.

## Làm gì để pin chậm chai?

Microsoft khuyên giữ mức pin trong khoảng 20% đến 80% khi tiện, tránh xả cạn nhiều lần và tránh nóng. Laptop có chế độ **Sạc thông minh** (Smart charging) hoặc giới hạn sạc trong phần mềm của hãng thì bật lên, nhất là khi bạn cắm điện suốt.

Cất máy lâu ngày thì để pin khoảng 40% đến 60%, chỗ khô và mát.

## Liên quan gì tới bạn

Mua laptop cũ, bạn có thể xin người bán cho chạy lệnh này ngay tại chỗ, mất chừng một phút. So phần trăm vừa tính với lời rao "pin zin, pin trâu".

Đem máy đi thay pin thì chụp lại báo cáo trước khi thay. Nhận máy về, chạy lệnh lần nữa và so hai dòng dung lượng. Hỏi cửa hàng pin bảo hành mấy tháng, phồng hoặc tụt nhanh có được đổi không, và nhờ ghi vào phiếu.

## Nguồn

- [Microsoft – Chăm sóc pin của bạn trong Windows](https://support.microsoft.com/vi-vn/windows/experience/power-battery/caring-for-your-battery-in-windows): lệnh tạo báo cáo pin, các mục nên xem, khoảng sạc 20–80%, cách xử lý pin phồng.
- [Microsoft Learn – Powercfg command-line options](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options): cú pháp `/batteryreport` và `/output`.
