---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Máy tính không lên màn hình nhưng vẫn chạy: làm gì trước?
duong_dan: may-tinh-khong-len-man-hinh
tu_khoa: máy tính không lên màn hình
mo_ta: Máy tính không lên màn hình dù quạt vẫn quay, đèn vẫn sáng: cách thử phím tắt, dây cáp, màn hình ngoài, RAM và nhận ra lúc nào phải nhờ thợ kiểm tra.
sapo: Máy tính không lên màn hình mà quạt vẫn chạy thì nhấn Windows + Ctrl + Shift + B, rồi kiểm tra dây và nguồn vào của màn hình. Vẫn đen thì rút hết thiết bị ngoài và khởi động lại.
ngay_dang: 2027-01-07
dang_luc: 2027-01-07T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn khi máy tính không lên màn hình
---
## Màn hình đen kiểu nào?

Nhìn kỹ màn hình và nghe tiếng máy trước khi bấm gì. Mỗi kiểu đen chỉ về một chỗ.

| Bạn thấy | Chỗ nghi nhất | Làm gì |
|---|---|---|
| Màn hình rời báo "No signal" | Dây cáp, cổng cắm, nguồn vào | Xem phần dây cáp |
| Đen nhưng còn con trỏ chuột | Windows đã chạy, giao diện bị treo | Xem phần còn con trỏ |
| Logo hãng hiện rồi mới đen | Trình điều khiển đồ họa | Xem phần chế độ an toàn |
| Đen từ lúc bấm nguồn, không logo, có thể kèm tiếng bíp | RAM, card đồ họa, bo mạch | Xem phần không có logo |
| Vừa gập máy, mở ra thì đen | Máy chưa thức dậy | Xem phần bấm phím |

## Việc đầu tiên: đánh thức màn hình bằng phím

Cách này không làm mất bài đang mở, dùng được trên cả Windows 10 và 11, nên thử trước.

1. Lắc chuột, nhấn một phím bất kỳ. Đèn nguồn đang nhấp nháy, hoặc máy vừa được gập lại, thì bấm nhẹ nút nguồn một cái để gọi máy dậy. Đèn sáng đều thì đừng bấm, có máy sẽ hiểu là lệnh tắt.
2. Nhấn **Windows + Ctrl + Shift + B**. Máy kêu bíp hoặc màn hình chớp là trình điều khiển đồ họa vừa khởi động lại.
3. Nhấn **Windows + P**, nhấn tiếp **P** rồi **Enter**. Lặp lại vài lần, mỗi lần chờ vài giây. Máy có thể đang xuất hình sang một màn hình khác, như tivi hay máy chiếu vừa rút ra.
4. Laptop thì bấm phím tăng độ sáng. Độ sáng tụt xuống thấp nhất nhìn rất giống màn hình tắt.

Chưa lên thì giữ nút nguồn 20 giây cho máy tắt, rồi bật lại. Bài chưa lưu sẽ mất ở bước này.

## Máy bàn: kiểm tra dây cáp và cổng cắm

- Xem đèn màn hình có sáng không. Đèn tắt thì kiểm tra dây điện của riêng màn hình.
- Rút hai đầu cáp HDMI hoặc DisplayPort ra, cắm lại cho chặt. Có cáp khác thì đổi thử.
- Bấm nút trên màn hình, chọn đúng nguồn vào (Input). Cáp cắm HDMI mà màn hình đang chờ DisplayPort thì vẫn đen.
- Nhìn phía sau thùng máy. Máy có card đồ họa rời thì cáp cắm vào cổng của card, thường nằm ngang ở phía dưới. Cổng trên bo mạch có thể không xuất hình.
- Cắm màn hình đó sang một máy khác. Vẫn đen thì lỗi ở màn hình, thùng máy không sao.

Laptop thì làm ngược lại. Nối sang tivi hoặc màn hình rời bằng HDMI rồi nhấn **Windows + P**. Tivi có hình thì phần lớn máy vẫn chạy, nghi tấm nền, cáp màn hình hoặc trình điều khiển đồ họa. Tranh thủ chép dữ liệu quan trọng ra ngay.

## Còn con trỏ chuột trên nền đen

Nhấn **Ctrl + Shift + Esc** mở Task Manager. Tìm **Windows Explorer**, bấm chuột phải và chọn **Restart**. Không thấy tên này thì vào **File > Run new task**, gõ `explorer.exe` rồi nhấn Enter. Nền máy và thanh tác vụ hiện lại là được.

## Có logo rồi mới đen: vào chế độ an toàn

Chế độ an toàn (Safe Mode) chỉ nạp những thứ tối thiểu. Vào đó có hình thì nghi trình điều khiển đồ họa hoặc phần mềm vừa cài. Ổ đĩa có mã hóa thì máy sẽ hỏi khóa BitLocker giữa chừng, nên dùng điện thoại tìm sẵn khóa trong tài khoản Microsoft của bạn.

1. Bật máy, khi logo Windows hiện thì giữ nút nguồn cho tắt. Làm hai lần.
2. Lần thứ ba, máy vào màn hình sửa chữa. Chọn **Troubleshoot > Advanced options > Startup Settings > Restart**.
3. Nhấn **F5** để vào chế độ an toàn có mạng.
4. Mở **Device Manager**, vào **Display adapters**, bấm chuột phải vào card đồ họa, chọn **Properties > Driver > Roll Back Driver** nếu lỗi có từ sau lần cập nhật. Nút này mờ thì chọn **Update driver**.
5. Khởi động lại như thường.

Dấu gạch nháy ở góc nền đen lại là chuyện khác, máy không tìm thấy ổ chứa Windows. Rút USB ra thử, không được thì đem kiểm tra ổ cứng.

## Máy tính không lên màn hình, cũng không có logo

Vừa thay RAM, tháo pin hoặc đặt lại BIOS thì cứ cắm điện và chờ. Máy phải dò lại bộ nhớ, trong lúc đó màn hình đen. ASUS ghi việc này mất khoảng 5 đến 10 phút tùy dung lượng RAM, và dặn đừng ép tắt máy trong lúc chờ.

Không đụng gì vào máy mà bị thì làm như sau:

1. Tắt máy, rút hết USB, máy in, tai nghe, ổ cứng rời, màn hình phụ. Bật lại.
2. Có tiếng bíp thì đếm số tiếng, quay một đoạn video. Mỗi hãng có bảng mã riêng, tra theo đúng mã máy.
3. Máy bàn, và chỉ khi bạn quen mở thùng máy: tắt máy, **rút dây điện**, chạm tay khô vào phần kim loại của vỏ máy để xả tĩnh điện. Tháo các thanh RAM, tránh sờ vào hàng chân vàng, rồi ấn thẳng xuống tới khi chốt tự khóa. Máy có hai thanh thì thử từng thanh một, mỗi lần đổi đều rút điện trước.

Lên hình khi chỉ gắn một thanh thì thanh kia hoặc khe cắm của nó có vấn đề. Không dám mở máy, hoặc laptop khó tháo, thì dừng ở bước 2.

Ngửi thấy mùi khét, máy nóng rát hoặc từng bị đổ nước thì rút điện ngay và đừng bật thử nữa.

## Liên quan gì tới bạn

Không lên hình chưa có nghĩa là mất dữ liệu. Ổ cứng thường vẫn nguyên, thợ có thể tháo ra đọc bằng máy khác. Vì vậy khi đem sửa, nói rõ ba điều: cần giữ dữ liệu, không cài lại Windows, không xóa ổ. Nhờ ghi vào phiếu nhận máy.

Ghi sẵn bốn điều cho thợ đỡ mò: lúc đen máy đang làm gì, có logo không, mấy tiếng bíp, cắm tivi có hình không. Có bốn điều đó thì thợ khoanh được chỗ hỏng nhanh hơn, bạn cũng khó bị báo thay cả bo mạch khi chỉ hỏng cáp.

## Nguồn

- [Microsoft – Khắc phục sự cố màn hình trống trong Windows](https://support.microsoft.com/vi-vn/windows/hardware/display-graphics/troubleshooting-blank-screens-in-windows): phím tắt, Windows Explorer, chế độ an toàn, quay lui trình điều khiển.
- [Microsoft – Môi trường phục hồi Windows](https://support.microsoft.com/vi-vn/windows/experience/backup-recovery/windows-recovery-environment): cách vào màn hình sửa chữa.
- [ASUS – Bo mạch chủ không nguồn, không khởi động, không hiển thị](https://www.asus.com/vn/support/faq/1042632/): kiểm tra cổng xuất hình, thử từng thanh RAM.
- [ASUS – Device Boot Failure or No Display After Boot](https://www.asus.com/support/faq/1014276/): thời gian máy dò lại bộ nhớ sau khi thay RAM, tháo pin.
- [ASUS – How to install DRAM on Motherboard](https://www.asus.com/support/faq/1047257/): rút dây điện trước khi tháo lắp RAM, chốt tự khóa.
- [ASUS – How to Install Memory on the MiniPC Motherboard](https://www.asus.com/support/faq/1054394/): tay khô, xả tĩnh điện.
- [ASUS – Màn hình LCD không hiển thị sau khi bật](https://www.asus.com/vn/support/faq/1012723/): chọn nguồn vào, đổi cáp, thử màn hình với máy khác.
