---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Lỗi màn hình xanh Windows: đọc mã lỗi và cách xử lý
duong_dan: loi-man-hinh-xanh
tu_khoa: lỗi màn hình xanh
mo_ta: Lỗi màn hình xanh Windows nói lên điều gì? Cách xem lại mã lỗi sau khi máy tự khởi động, bảng 8 mã hay gặp, thứ tự sửa và lúc nên nghi phần cứng.
sapo: Gặp lỗi màn hình xanh một lần rồi máy chạy lại bình thường thì thường chưa phải sửa gì. Bị lặp lại thì chụp dòng Stop code, tháo thiết bị mới lắp, cập nhật Windows rồi dò theo mã.
ngay_dang: 2027-01-18
dang_luc: 2027-01-18T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn đọc mã khi gặp lỗi màn hình xanh Windows
---
## Lỗi màn hình xanh là gì, vì sao máy tự tắt?

Windows gặp lỗi ở tầng sâu, chạy tiếp thì có thể ghi hỏng dữ liệu, nên nó tự dừng rồi khởi động lại. Màn hình xanh là lời báo cho việc dừng đó.

Từ Windows 11 bản 24H2, nền đã đổi sang đen. Vẫn có câu báo thiết bị gặp sự cố và một dòng mã thì đó là cùng loại lỗi. Màn hình đen trống trơn, không chữ nào, lại là chuyện khác.

Microsoft từng phân tích nguyên nhân các lần dừng máy. Khoảng 70% do trình điều khiển (driver) của hãng thứ ba, 10% do phần cứng, 5% do mã của Microsoft, còn lại không xác định được. Vì vậy hãy nghi driver trước, đừng vội mua RAM mới.

## Lấy mã lỗi ở đâu khi màn hình tắt quá nhanh?

Cần hai thứ. **Stop code** là tên viết hoa nối bằng gạch dưới, ví dụ `MEMORY_MANAGEMENT`. Dòng **What failed** có khi hiện kèm, ghi tên một tệp `.sys`, thường là driver gây lỗi.

Không kịp chụp thì xem lại sau khi máy đã vào Windows:

1. Nhấn **Windows + R**, gõ `perfmon /rel` rồi Enter để mở **Reliability Monitor**. Windows tiếng Anh thì gõ `reliability` trong Start cũng ra.
2. Bấm vào ngày có dấu X đỏ.
3. Xem mục báo Windows tắt không đúng cách hoặc lỗi phần cứng, mở chi tiết. Ở đó có khi ghi kèm số dạng `0x0000001a`, không có thì lần sau dùng điện thoại quay lại màn hình.

Ghi mã, ngày giờ, lúc đó đang làm gì. Ba lần ba mã khác nhau cũng là manh mối, hay gặp khi RAM hoặc nguồn điện có vấn đề.

## Bảng đọc 8 mã hay gặp

Mã chỉ cho biết hướng tìm, chưa chỉ đích danh món nào hỏng.

| Stop code | Số | Nghĩa | Xem trước |
|---|---|---|---|
| `IRQL_NOT_LESS_OR_EQUAL` | 0xA | Driver hoặc RAM đọc nhầm vùng nhớ | Driver, RAM |
| `PAGE_FAULT_IN_NONPAGED_AREA` | 0x50 | Gọi tới vùng nhớ không hợp lệ | Driver, diệt virus vừa cài, RAM |
| `MEMORY_MANAGEMENT` | 0x1A | Lỗi nặng khi quản lý bộ nhớ | RAM |
| `CRITICAL_PROCESS_DIED` | 0xEF | Một tiến trình sống còn của Windows bị dừng | Tệp hệ thống, ổ đĩa |
| `VIDEO_TDR_FAILURE` | 0x116 | Card đồ họa treo, khởi động lại không được | Driver đồ họa, nhiệt độ |
| `DRIVER_POWER_STATE_FAILURE` | 0x9F | Driver lỗi lúc máy ngủ hoặc thức dậy | Driver Wi-Fi, đồ họa, thiết bị USB |
| `WHEA_UNCORRECTABLE_ERROR` | 0x124 | Phần cứng báo lỗi nặng | Nhiệt độ, nguồn, ép xung |
| `INACCESSIBLE_BOOT_DEVICE` | 0x7B | Không đọc được ổ chứa Windows lúc khởi động | Ổ đĩa, cài đặt BIOS vừa đổi |

Cột "Xem trước" là gợi ý xếp theo nghĩa của mã, để bạn biết bắt đầu từ đâu.

## Máy còn vào được Windows: sửa theo thứ tự này

Chép tài liệu quan trọng ra ổ rời trước. Máy đang hay dừng đột ngột thì file đang mở rất dễ hỏng. Xong mỗi bước, dùng máy một hai ngày rồi hãy sang bước kế.

1. **Tháo món mới lắp.** RAM, USB Wi-Fi, ổ cứng, card vừa thêm trước hôm bị lỗi. Phần mềm mới cài trong tuần đó cũng gỡ ra.
2. **Xem dung lượng ổ C.** Microsoft khuyên để trống khoảng 10 đến 15%.
3. **Cập nhật Windows và driver.** Windows 11 vào **Cài đặt > Windows Update > Tùy chọn nâng cao > Cập nhật tùy chọn** (Optional updates). Windows 10 vào **Cài đặt > Cập nhật & Bảo mật > Windows Update**. Driver đồ họa và chipset thì lấy ở trang hỗ trợ của hãng máy.
4. **Tìm dấu chấm than.** Trong Device Manager, thiết bị nào có dấu chấm than vàng thì bấm chuột phải, chọn **Update driver**. Lỗi có từ ngay sau một lần cập nhật driver thì vào **Properties > Driver > Roll Back Driver**.
5. **Sửa tệp hệ thống.** Mở Command Prompt bằng **Run as administrator**, chạy lần lượt hai lệnh, lệnh đầu xong mới gõ lệnh sau:

`DISM.exe /Online /Cleanup-image /Restorehealth`

`sfc /scannow`

6. **Thử RAM.** Nhấn **Windows + R**, gõ `mdsched`, chọn khởi động lại và kiểm tra. Kết quả hiện ở góc phải sau khi đăng nhập, có khi phải chờ vài phút. Có báo lỗi thì tháo bớt một thanh, chạy thử lại để tìm thanh hỏng.

Đừng tải các công cụ "sửa màn hình xanh một chạm". Chúng không đọc được nguyên nhân tốt hơn các bước trên, còn bạn phải giao quyền quản trị cho một phần mềm lạ.

## Máy xanh rồi khởi động lại liên tục

Bật máy, giữ nút nguồn cho tắt khi logo Windows vừa hiện, làm hai lần. Lần thứ ba máy vào màn hình sửa chữa. Từ đó chọn **Troubleshoot > Advanced options**, rồi đi theo thứ tự:

- **Startup Repair:** máy tự dò và sửa lỗi khởi động.
- **Uninstall Updates:** dùng khi lỗi có ngay sau một bản cập nhật Windows.
- **Startup Settings > Restart**, rồi nhấn **4** hoặc **F4** để vào chế độ an toàn. Gỡ driver, phần mềm vừa cài từ đây.
- **System Restore:** đưa tệp hệ thống về mốc cũ, không xóa tài liệu của bạn. Phần mềm cài sau mốc đó có thể mất.

> Windows 11 đời mới có thêm mục **Point-in-time restore** (Khôi phục theo thời điểm), rất dễ nhầm với System Restore. Mục này đưa cả tài liệu trên ổ C về mốc cũ, file tạo sau mốc đó sẽ mất. Chưa chép dữ liệu ra thì đừng chọn.

Máy hỏi khóa BitLocker thì dùng điện thoại vào `aka.ms/myrecoverykey`, đăng nhập tài khoản Microsoft và tìm khóa có mã trùng 8 ký tự đầu. Mục **Reset this PC** để sau cùng, khi dữ liệu đã nằm chỗ khác.

## Lúc nào nên nghi phần cứng?

- Vẫn xanh trong chế độ an toàn, hoặc ngay lúc cài lại Windows.
- Mã 0x124 lặp lại dù máy đã được vệ sinh và không ép xung.
- Công cụ kiểm tra RAM báo lỗi.
- BIOS lúc thấy ổ cứng, lúc không.

Gặp một trong bốn dấu hiệu này thì dừng cài tới cài lui, đem máy đi kiểm tra.

## Liên quan gì tới bạn

Nhiều tiệm gặp màn hình xanh là cài lại Windows ngay. Làm vậy hết được lỗi driver, nhưng RAM hay ổ cứng hỏng thì vài hôm sau lại bị, còn bạn mất công cài lại chữ ký số, phần mềm kế toán, Zalo. Đưa cho thợ danh sách mã kèm ngày giờ, rồi hỏi: "Đã thử RAM và đọc tình trạng ổ cứng chưa, kết quả ra sao?"

Màn hình xanh thật không bao giờ hiện số điện thoại để bạn gọi. Trang web tràn màn hình, kêu inh ỏi, bắt gọi "hỗ trợ Microsoft" là lừa đảo. Nhấn **Alt + F4** hoặc mở Task Manager để đóng trình duyệt.

## Nguồn

- [Microsoft – Khắc phục sự cố khởi động lại đột ngột và mã dừng](https://support.microsoft.com/vi-vn/windows/experience/performance-optimization/troubleshooting-windows-unexpected-restarts-and-stop-code-errors): các bước sửa cơ bản, màu màn hình theo bản Windows, dung lượng trống.
- [Microsoft Learn – Stop code error troubleshooting](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting): tỷ lệ các nhóm nguyên nhân.
- [Microsoft Learn – Bug Check Code Reference](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2): tên, số và nghĩa từng mã.
- [Microsoft – Cách khắc phục lỗi 0xA](https://support.microsoft.com/vi-vn/windows/experience/performance-optimization/how-to-fix-error-0xa-irql-not-less-or-equal): cập nhật tùy chọn, kiểm tra RAM.
- [Microsoft – Bộ kiểm tra Tệp Hệ thống](https://support.microsoft.com/vi-vn/windows/experience/backup-recovery/use-the-system-file-checker-tool-to-repair-missing-or-corrupted-system-files): thứ tự chạy DISM và sfc.
- [Microsoft – Môi trường phục hồi Windows](https://support.microsoft.com/vi-vn/windows/experience/backup-recovery/windows-recovery-environment): vào màn hình sửa chữa, công dụng từng mục.
- [Microsoft – Khôi phục theo thời điểm cho Windows](https://support.microsoft.com/vi-vn/windows/experience/backup-recovery/point-time-restore-for-windows): mục này đưa cả tệp cá nhân về mốc cũ.
- [Microsoft Learn – perfmon](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/perfmon): lệnh mở Reliability Monitor.
- [Microsoft – Cài đặt khởi động Windows](https://support.microsoft.com/vi-vn/windows/experience/startup-boot/windows-startup-settings): phím vào chế độ an toàn.
- [Microsoft – Find your BitLocker recovery key](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key): chỗ tìm khóa khôi phục.
