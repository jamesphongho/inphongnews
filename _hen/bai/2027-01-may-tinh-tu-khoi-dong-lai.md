---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Máy tính tự khởi động lại liên tục: tìm nguyên nhân ở đâu?
duong_dan: may-tinh-tu-khoi-dong-lai
tu_khoa: máy tính tự khởi động lại
mo_ta: Máy tính tự khởi động lại do cập nhật, nóng, nguồn điện hay lỗi Windows? Cách xem nhật ký để biết nguyên nhân và việc nên làm cho từng trường hợp.
sapo: Máy tính tự khởi động lại thì mở Trình xem Sự kiện, tìm mã 1074 hoặc 41 đúng giờ máy tắt. Mã 1074 là có chương trình ra lệnh, mã 41 là máy tắt ngang vì mất điện, quá nóng hoặc lỗi.
ngay_dang: 2027-01-14
dang_luc: 2027-01-14T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn tìm nguyên nhân máy tính tự khởi động lại
---
## Nhớ lại lúc máy tắt, bạn đã đoán được một nửa

Trước khi bấm gì, so lần tắt gần nhất với bảng này.

| Máy khởi động lại kiểu nào | Nghi trước |
|---|---|
| Có chữ đang cập nhật, hoặc xảy ra lúc đêm khuya | Windows Update |
| Hiện màn hình báo lỗi rồi mới tắt | Lỗi driver, RAM, Windows |
| Tắt phụt lúc chơi game, xuất video, máy rất nóng | Quá nhiệt hoặc nguồn yếu |
| Tắt phụt cả lúc đang rảnh, động dây là tắt | Dây nguồn, ổ cắm, bộ nguồn |
| Lên tới logo lại quay về đầu | Windows không khởi động nổi |

Máy còn vào được Windows thì chép tài liệu quan trọng ra ổ rời ngay. Mỗi lần tắt ngang là một lần tệp đang mở có thể hỏng.

## Xem nhật ký khi máy tính tự khởi động lại

Windows ghi lại từng lần tắt máy. Cách xem này dùng được trên cả Windows 10 và 11:

1. Nhấn **Windows + R**, gõ `eventvwr` rồi Enter để mở **Trình xem Sự kiện** (Event Viewer).
2. Bên trái, mở **Nhật ký Windows > Hệ thống** (Windows Logs > System).
3. Bên phải, chọn **Lọc nhật ký hiện tại** (Filter Current Log).
4. Ở ô ghi mã sự kiện, gõ `41,1074,6008` rồi bấm **OK**.
5. Tìm dòng trùng giờ máy vừa tắt, bấm vào và đọc phần mô tả.

Cách hiểu ba mã này:

- **1074:** một chương trình hoặc người dùng đã ra lệnh khởi động lại. Mô tả ghi luôn tên chương trình và lý do.
- **41** (nguồn Kernel-Power): máy khởi động lại mà trước đó không tắt đàng hoàng.
- **6008:** lần tắt trước nằm ngoài dự kiến, thường đi cùng mã 41.

Thấy mã 41 đừng vội kết luận "hỏng nguồn". Mã này chỉ cho biết máy đã tắt ngang, còn lý do phải tìm tiếp. Bấm thẻ **Chi tiết** (Details), xem dòng **BugcheckCode**. Khác 0 là Windows gặp lỗi dừng. Số này viết theo hệ thập phân, đổi sang hệ 16 mới tra được, ví dụ 159 là 0x9F. Bằng 0 thì hay liên quan tới điện, nhiệt hoặc phần cứng. Riêng lần nào bạn tự giữ nút nguồn để tắt máy treo thì cũng sinh ra mã 41 với số 0, bỏ qua dòng đó.

## Có mã 1074: máy làm theo lệnh

Tên chương trình thường là thành phần cập nhật của Windows. Khi đó máy không hỏng. Trên Windows 11, vào **Cài đặt > Windows Update > Tùy chọn nâng cao > Giờ hoạt động** (Active hours), chọn **Thủ công** rồi đặt khung giờ bạn hay dùng máy. Windows sẽ tránh tự khởi động lại trong khung đó. Windows 10 để mục này ở **Cài đặt > Cập nhật & Bảo mật > Windows Update > Thay đổi giờ hoạt động** (Change active hours).

Tên là phần mềm của hãng máy hay phần mềm bạn mới cài thì mở phần mềm ấy xem lịch cập nhật. Không biết nó là gì thì quét bằng Bảo mật Windows trước.

## Mã 41, BugcheckCode khác 0: giữ màn hình lỗi lại để đọc

Windows mặc định tự khởi động lại sau lỗi, nên mã lỗi lướt qua mất. Tắt tính năng này đi:

1. Nhấn **Windows + R**, gõ `sysdm.cpl` rồi Enter.
2. Chọn thẻ **Nâng cao** (Advanced). Ở phần **Khởi động và Phục hồi** (Startup and Recovery), bấm **Cài đặt**.
3. Bỏ dấu ở **Tự động khởi động lại** (Automatically restart), bấm **OK**.

Lần sau gặp lỗi, màn hình sẽ dừng lại cho bạn chụp mã. Nhớ giữ nút nguồn để tắt sau khi chụp xong.

Trong lúc chờ, rút bớt ổ cứng rời, máy in, đầu đọc thẻ. Gỡ phần mềm hoặc driver vừa cài ngay trước khi máy bắt đầu đổ bệnh.

## Mã 41, BugcheckCode bằng 0: kiểm điện, nhiệt, RAM

Làm lần lượt, mỗi lần đổi một thứ rồi dùng máy vài tiếng:

1. **Điện:** cắm thẳng vào ổ tường, bỏ ổ nối dài. Máy bàn thì xem dây nguồn phía sau có lỏng không. Laptop chỉ tắt khi rút sạc thì nghi pin.
2. **Nhiệt:** sờ vỏ, nghe quạt. Máy tắt lúc làm việc nặng thì dọn khe gió và thử lại đúng việc đó.
3. **Ép xung:** máy từng ép xung CPU, RAM thì trả về mặc định.
4. **RAM:** lưu hết bài, nhấn **Windows + R**, gõ `mdsched`, chọn khởi động lại và kiểm tra. Máy báo có lỗi thì cần thay hoặc cắm lại thanh RAM.
5. **Bộ nguồn:** vừa gắn thêm card đồ họa hay ổ cứng mà máy bắt đầu tắt thì bộ nguồn có thể không đủ công suất.

Bộ nguồn máy bàn còn giữ điện sau khi rút, đừng tự mở vỏ của nó.

## Khởi động lại mãi, không vào được Windows

Rút hết thiết bị cắm ngoài, chỉ chừa chuột và bàn phím. Windows khởi động hỏng vài lần liên tiếp thường tự vào **Môi trường phục hồi** (Windows RE). Từ đó:

- Chọn **Khắc phục sự cố > Tùy chọn nâng cao > Sửa chữa khởi động** (Startup Repair).
- Mới cập nhật xong thì thử **Gỡ cài đặt bản cập nhật** (Uninstall Updates).
- Muốn đọc được lỗi thì vào **Thiết đặt khởi động** (Startup Settings), chọn mục tắt tự khởi động lại khi hệ thống lỗi.

Máy có mã hóa ổ đĩa có thể đòi khóa khôi phục BitLocker, tìm sẵn khóa 48 chữ số trong tài khoản Microsoft bằng điện thoại. Cài lại Windows để sau cùng, khi dữ liệu đã được chép ra.

Máy tắt ngay cả trước khi hiện logo Windows thì bỏ qua các bước phần mềm, đem kiểm tra phần cứng.

## Liên quan gì tới bạn

Khu nhà hay chập chờn điện mùa nóng, máy bàn sẽ tắt ngang theo. Để ý đèn phòng có nháy cùng lúc không. Có thì thử máy ở ổ cắm khác hoặc nhà khác trước khi thay linh kiện. Máy tính tiền, máy làm sổ sách nên có bộ lưu điện (UPS) để kịp lưu bài và tắt đúng cách.

Khi đem sửa, đưa thợ ảnh chụp dòng nhật ký, giờ máy tắt và việc bạn đang làm lúc đó. Lỗi lúc có lúc không rất khó bắt tại tiệm, ba thông tin này giúp thợ dựng lại đúng cảnh.

## Nguồn

- [Microsoft Learn – Event ID 41: The system has rebooted without cleanly shutting down first](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/event-id-41-restart): ý nghĩa mã 41, BugcheckCode, các thứ cần kiểm.
- [Microsoft Learn – Troubleshoot unexpected reboots using system event logs](https://learn.microsoft.com/en-us/troubleshoot/windows-server/performance/troubleshoot-unexpected-reboots-system-event-logs): phân biệt mã 1074, 41 và 6008.
- [Microsoft Learn – Configure system failure and recovery options](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/configure-system-failure-and-recovery-options): tùy chọn tự động khởi động lại.
- [Microsoft – Luôn cập nhật PC của bạn với giờ hoạt động](https://support.microsoft.com/vi-vn/windows/deployment/updates-lifecycle/keep-your-pc-up-to-date-with-active-hours): đặt giờ hoạt động.
- [Microsoft – Cài đặt khởi động Windows](https://support.microsoft.com/vi-vn/windows/experience/startup-boot/windows-startup-settings): mục tắt tự khởi động lại khi hệ thống lỗi.
- [Microsoft – Môi trường phục hồi Windows](https://support.microsoft.com/vi-vn/windows/experience/backup-recovery/windows-recovery-environment): Sửa chữa khởi động, gỡ bản cập nhật.
