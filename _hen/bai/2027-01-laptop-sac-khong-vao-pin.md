---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Laptop sạc không vào pin: do sạc, do pin hay do cài đặt?
duong_dan: laptop-sac-khong-vao-pin
tu_khoa: laptop sạc không vào pin
mo_ta: Laptop sạc không vào pin: nhìn mức phần trăm và biểu tượng pin để biết do chế độ giữ pin, do củ sạc yếu hay do pin hỏng, kèm cách thử từng món tại nhà.
sapo: Laptop sạc không vào pin mà dừng ở 60%, 80% hay trên 95% thì thường do chế độ bảo vệ pin. Dừng ở mức thấp hơn hoặc tụt dần thì kiểm tra ổ điện, dây, củ sạc rồi mới tới pin.
ngay_dang: 2027-01-28
dang_luc: 2027-01-28T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn tìm lỗi khi laptop sạc không vào pin
---
## Nhìn phần trăm pin trước khi đổ lỗi cho củ sạc

Cắm sạc, chờ vài phút rồi bấm vào biểu tượng pin ở góc phải màn hình.

| Bạn thấy | Nhiều khả năng do | Làm gì |
|---|---|---|
| Đứng yên ở khoảng 60% hoặc 80%, có hình phích cắm | Chế độ giữ pin của hãng | Xem phần cài đặt |
| Biểu tượng pin có hình trái tim | Sạc thông minh đang bật | Bình thường |
| Đứng ở 95 đến 99% | Máy chưa tới ngưỡng sạc lại | Bình thường |
| Có phích cắm nhưng phần trăm vẫn tụt | Củ sạc không đủ công suất | Xem phần củ sạc |
| Không có phích cắm | Điện chưa vào tới máy | Xem phần dây và ổ cắm |
| Có phích cắm, kẹt ở mức thấp như 0%, 15% | Pin, driver pin hoặc mạch sạc | Xem phần thử pin |

Hình phích cắm là manh mối chính. Có nó thì điện đã vào máy, dây và ổ cắm coi như ổn.

## Do cài đặt: máy cố ý không sạc đầy

Pin lithium-ion để ở 100% suốt sẽ mau chai. Vì vậy nhiều hãng cho máy dừng sớm.

- **ASUS:** trong ứng dụng MyASUS có chế độ giữ pin ở 80% hoặc 60%. Muốn đầy thì chọn mức sạc 100%.
- **Lenovo, HP, Dell, Acer, MSI:** tìm trong ứng dụng đi kèm máy hoặc trong BIOS, mục có chữ Battery, Charge Limit, Conservation hay Battery Health. Tên gọi tùy đời máy.
- **Sạc thông minh** (Smart charging) trên Windows 11: rê chuột vào biểu tượng pin thấy "Fully Smart charged" là nó đang chạy. Cách tắt nằm ở trang hỗ trợ của hãng máy.

Cài lại Windows chưa chắc gỡ được giới hạn này, vì có máy đặt nó trong BIOS. Ngồi bàn cắm điện cả ngày thì cứ để nguyên, pin bền hơn. Chỉ cần sạc đầy trước chuyến đi xa.

Con số 95% cũng vậy. ASUS giải thích rằng pin đã đầy rồi tụt xuống 95 đến 99% thì máy chờ xuống dưới 95% mới sạc tiếp.

## Do dây, ổ cắm hay củ sạc

Làm từ ngoài vào trong, mỗi lần đổi đúng một món:

1. Cắm thẳng vào ổ tường, bỏ ổ nối dài. Cắm thử quạt hay sạc điện thoại vào ổ đó xem có điện không.
2. Ấn chặt ba chỗ nối: phích vào ổ, dây vào củ sạc, đầu cắm vào máy. Dây nguồn rời ở đầu củ sạc lỏng ra là chuyện rất thường.
3. Xem đèn trên củ sạc, nếu có. Cắm vào máy mà đèn tắt phụt thì rút ra ngay. Có thể củ sạc hoặc cổng sạc đang chập.
4. Sờ dọc dây tìm chỗ gập, sủi hoặc hở. Dây hỏng thì bỏ, đừng quấn băng keo dùng tiếp.
5. Lắc nhẹ đầu cắm. Phích cắm trên màn hình lúc hiện lúc mất là cổng sạc đã lỏng, cần thợ.

**Máy sạc bằng USB-C** có thêm ba cái bẫy. Chỉ một số cổng USB-C trên máy nhận sạc, thử sang cổng còn lại hoặc tìm cổng có hình pin, tia sét. Củ sạc điện thoại thường quá yếu, Windows sẽ báo "Slow charger", vừa cắm vừa dùng thì pin vẫn tụt. Dây cáp cũng phải chịu được công suất mà máy cần. Cắm trực tiếp vào máy, đừng đi qua bộ chia.

Muốn biết củ sạc bao nhiêu watt, xem dòng Output rồi lấy số V nhân số A. Ví dụ 20V và 3,25A là 65W. So với con số in dưới đáy máy hoặc trên củ sạc gốc.

## Laptop sạc không vào pin dù củ sạc tốt: thử tới pin

Lưu hết bài đang làm rồi đi từng bước.

1. **Để máy nguội.** Máy đang nóng rát thì tắt, chờ về mức bình thường rồi sạc lại. Nhiều máy tự ngừng sạc khi pin quá nóng.
2. **Tắt hẳn máy và sạc 30 phút.** Mở lên thấy tăng thì pin vẫn nhận điện, nghi củ sạc yếu hoặc phần mềm. Máy cất lâu ngày không dùng thì ASUS khuyên để cắm sạc qua đêm, với điều kiện pin không phồng, không nóng bất thường.
3. **Cài lại driver pin.** Cắm sạc, mở **Device Manager**, vào **Batteries** (Pin). Bấm chuột phải **Microsoft ACPI-Compliant Control Method Battery**, chọn **Uninstall device**. Làm tương tự với **Microsoft AC Adapter**, rồi khởi động lại. Windows tự cài lại cả hai.
4. **Đặt lại chip lo phần nguồn.** Máy ASUS làm thế này: tắt máy, rút hết thiết bị ngoài, vẫn cắm sạc, giữ nút nguồn 40 giây rồi bật lại. Hãng khác có cách riêng, tra theo đúng mã máy. Lần bật đầu, màn hình có thể đen tới khoảng 10 phút. Cứ cắm sạc và chờ, đừng tắt ngang.
5. **Xem pin còn bao nhiêu sức.** Mở Command Prompt, gõ lệnh dưới rồi mở tệp mà nó báo:

`powercfg /batteryreport`

Trong mục Installed batteries, dòng Full charge capacity thấp hơn hẳn Design capacity là pin đã chai. Mục này ghi không có pin nào thì cáp pin lỏng hoặc pin đã hỏng.

Đừng cập nhật BIOS lúc pin còn thấp mà sạc chập chờn. Mất điện giữa chừng có thể làm máy không khởi động được.

## Khi nào phải dừng ngay?

Bàn di chuột đội lên, nắp đáy hở mép, máy kê không phẳng, có mùi hắc: pin có thể đang phồng. Tắt máy, rút sạc, không ép nắp lại và đem đi kiểm tra. Cũng đừng cố sạc qua đêm để thử.

## Liên quan gì tới bạn

Cách tách lỗi nhanh nhất là mượn củ sạc cùng hãng, cùng loại đầu cắm của đồng nghiệp. Với sạc đầu tròn, số V phải bằng nhau, số A bằng hoặc lớn hơn. Với sạc USB-C, so số W. Sạc mượn vào điện là bạn chỉ cần thay củ sạc. Sạc mượn cũng không vào thì hỏi thợ: "Đã thử pin khác trên máy này chưa, hay hỏng mạch sạc?" Hai lỗi đó cách sửa khác hẳn nhau.

Máy vẫn chạy khi cắm điện thì bạn còn dùng được trong lúc chờ sửa. Nhưng nhà hay cúp điện hoặc phích lỏng thì nhớ lưu bài liên tục, vì pin không còn đỡ cho bạn nữa.

## Nguồn

- [ASUS – Khắc phục pin không sạc được, không sạc đầy](https://www.asus.com/vn/support/faq/1012793/): kiểm tra củ sạc, mức dừng 60%, 80%, 95%, cài lại driver pin.
- [ASUS – Cách thiết lập lại Embedded Controller](https://www.asus.com/vn/support/faq/1050239/): cắm sạc và giữ nút nguồn 40 giây.
- [ASUS – Device Boot Failure or No Display After Boot](https://www.asus.com/support/faq/1014276/): thời gian màn hình đen sau khi đặt lại.
- [Microsoft – Sử dụng Sạc thông minh trong Windows](https://support.microsoft.com/vi-vn/windows/experience/power-battery/use-smart-charging-in-windows): biểu tượng trái tim, vì sao pin không lên 100%.
- [Microsoft – Khắc phục sự cố USB-C trong Windows](https://support.microsoft.com/vi-vn/windows/hardware/usb/fix-usb-c-problems-in-windows): cảnh báo sạc chậm, cổng, cáp và công suất.
- [Microsoft – Chăm sóc pin của bạn trong Windows](https://support.microsoft.com/vi-vn/windows/experience/power-battery/caring-for-your-battery-in-windows): báo cáo pin, pin phồng, nhiệt độ.
