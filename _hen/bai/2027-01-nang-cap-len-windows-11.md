---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Nâng cấp lên Windows 11: kiểm tra máy và làm thế nào?
duong_dan: nang-cap-len-windows-11
tu_khoa: nâng cấp lên Windows 11
mo_ta: Nâng cấp lên Windows 11 từ Windows 10: cách kiểm tra máy đủ điều kiện, sao lưu, các bước làm, máy không đủ thì dùng ESU tới 12/10/2027 thế nào.
sapo: Trước khi nâng cấp lên Windows 11, chạy PC Health Check xem máy có đủ điều kiện và sao lưu dữ liệu. Máy đạt thì vào Windows Update để nâng miễn phí. Chưa đạt thì đăng ký ESU.
ngay_dang: 2027-01-04
dang_luc: 2027-01-04T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn nâng cấp lên Windows 11
---
## Có cần nâng cấp lên Windows 11 không?

Nên, nếu máy đủ điều kiện. Microsoft đã ngừng hỗ trợ Windows 10 từ ngày 14/10/2025. Máy vẫn chạy, nhưng không còn nhận bản vá bảo mật thường kỳ, lỗ hổng mới phát hiện sẽ để hở.

Cần thêm thời gian thì có chương trình **Bản cập nhật bảo mật mở rộng** (ESU). Tính tới tháng 1/2027, Microsoft ghi ESU cho người dùng cá nhân kéo dài tới 12/10/2027. Phần dưới có cách đăng ký.

## Kiểm tra máy có đủ điều kiện không

1. Gõ `PC Health Check` vào ô tìm kiếm trên thanh tác vụ. Chưa có thì tải từ trang của Microsoft.
2. Mở ra, bấm **Kiểm tra ngay** (Check now).
3. Đọc kết quả. Không đạt thì ứng dụng ghi rõ vướng chỗ nào.

Mức tối thiểu Microsoft đưa ra:

| Mục | Windows 11 cần | Xem ở đâu trên Windows 10 |
|---|---|---|
| Bộ xử lý | 64 bit, 2 nhân, 1 GHz trở lên, nằm trong danh sách tương thích | PC Health Check |
| RAM | 4 GB | Cài đặt > Hệ thống > Giới thiệu |
| Ổ lưu trữ | Ổ từ 64 GB trở lên | Cài đặt > Hệ thống > Lưu trữ |
| TPM | Phiên bản 2.0 | Windows + R, gõ `tpm.msc` |
| Khởi động | UEFI, có khả năng Secure Boot | PC Health Check |
| Bản Windows đang chạy | Windows 10 phiên bản 2004 trở lên | Windows + R, gõ `winver` |

RAM 4 GB là mức để cài được. Máy chỉ có 4 GB mà mở nhiều trang web thì dễ ì, nên nâng RAM trước nếu máy cho phép.

**Chỉ vướng TPM** thì chưa chắc phải đổi máy. Microsoft cho biết phần lớn máy bán ra trong vài năm gần đây chạy được TPM 2.0, có máy chỉ đang tắt. Tên mục này trong BIOS khác nhau theo hãng, ví dụ Intel PTT hoặc AMD fTPM. Trước khi đụng vào BIOS, hãy lưu sẵn khóa khôi phục BitLocker (tìm ở `aka.ms/myrecoverykey`) nếu ổ đĩa đang mã hóa, vì đổi cài đặt TPM có thể khiến máy hỏi khóa này. Không có khóa thì không mở được ổ, dữ liệu coi như mất. Không quen BIOS thì nhờ thợ bật giúp.

## Chuẩn bị gì trước khi bấm nâng cấp?

- **Sao lưu.** Chép tài liệu, ảnh và dữ liệu Zalo cần giữ sang ổ cứng rời, mở thử vài file trên ổ đó. Nâng cấp thường giữ nguyên file, nhưng mất điện hay hỏng ổ giữa chừng thì chỉ bản sao mới cứu được.
- **Xem bản quyền.** Vào **Cài đặt > Cập nhật & Bảo mật > Kích hoạt** (Settings > Update & Security > Activation). Windows 10 đang có bản quyền thì nâng lên không phải mua lại.
- **Chừa chỗ trống.** Công cụ của Microsoft cần ít nhất 9 GB để tải về.
- **Cắm sạc** và chọn lúc không cần máy trong vài giờ.

## Các bước nâng cấp

1. Vào **Cài đặt > Cập nhật & Bảo mật > Windows Update**, bấm **Kiểm tra bản cập nhật** (Check for updates). Cài hết bản đang chờ rồi khởi động lại.
2. Thấy lời mời lên Windows 11 thì bấm tải và cài đặt. Trong lúc tải, bạn vẫn dùng máy được.
3. Máy đạt mà chưa thấy lời mời: có thể Microsoft tạm hoãn cho kiểu máy này vì phát hiện lỗi tương thích. Chờ thêm là cách an toàn.
4. Ứng dụng kiểm tra và Windows Update đều không báo vướng gì mà bạn muốn làm ngay thì mở trang tải Windows 11 của Microsoft, lấy **Trợ lý cài đặt Windows 11** (Installation Assistant). Chạy nó, bấm **Chấp nhận và cài đặt** (Accept and install), xong thì bấm khởi động lại.
5. Máy sẽ tự khởi động lại vài lần. Đừng tắt nguồn, kể cả khi thấy đứng lâu ở một con số.

Vào được màn hình chính, gõ `winver` thấy ghi Windows 11 là xong. Kiểm tra tiếp Wi-Fi, âm thanh, máy in, rồi chạy Windows Update thêm một lượt để lấy trình điều khiển.

**Không ưng bản mới:** chép file mới làm ra ngoài trước, rồi vào **Cài đặt > Hệ thống > Khôi phục** (Settings > System > Recovery), bấm **Quay lại** (Go back). Phần lớn trường hợp, Microsoft cho 10 ngày kể từ lúc nâng cấp. File cá nhân được giữ, còn ứng dụng, trình điều khiển cài sau khi nâng cấp và các cài đặt đã đổi thì bị gỡ. Trong 10 ngày đó đừng dọn thư mục Windows.old, xóa rồi là hết đường quay lại.

## Máy không đủ điều kiện thì sao?

Đừng dùng các mẹo lách để cài bằng được. Microsoft ghi rõ máy không đạt mà vẫn cài thì không được bảo đảm nhận bản cập nhật, tức là quay lại đúng vấn đề bạn đang muốn tránh.

Việc nên làm là đăng ký ESU:

1. Máy phải chạy Windows 10 phiên bản 22H2 và đã cài đủ bản cập nhật, gồm cả gói KB5126256. Gói này thường tự về qua Windows Update, cài xong máy tự khởi động lại, nên lưu file đang mở trước.
2. Vào **Cài đặt > Cập nhật & Bảo mật > Windows Update**, bấm **Đăng ký ngay** (Enroll now). Không thấy dòng này thì máy còn thiếu điều kiện ở bước 1, hoặc đang do công ty, trường học quản lý.
3. Đăng nhập tài khoản Microsoft có quyền quản trị trên máy. Bật đồng bộ cài đặt PC thì không mất thêm tiền. Hai cách khác là đổi 1.000 điểm Microsoft Rewards hoặc mua một lần.

Một lần đăng ký dùng được cho tối đa 10 máy. ESU chỉ vá lỗi bảo mật, không thêm tính năng. Chương trình này dành cho người dùng cá nhân, Microsoft không cho dùng vào mục đích kinh doanh. Máy công ty có chương trình ESU riêng, hãy hỏi bộ phận kỹ thuật.

## Liên quan gì tới bạn

Máy dùng để kê khai thuế, ký số hay chạy phần mềm kế toán thì đừng nâng giữa kỳ nộp tờ khai. Hỏi nhà cung cấp ba câu trước: phần mềm đã chạy trên Windows 11 chưa, USB ký số cần bản cài nào, dữ liệu sao lưu ở đâu. Sau khi nâng, ký thử một file rồi mới coi là ổn.

Tiệm nào báo máy không đạt mà vẫn nhận "ép lên Windows 11", hãy hỏi họ sau này máy có nhận được bản cập nhật không. Câu trả lời lấp lửng thì đừng làm. Máy gia đình giữ Windows 10 kèm ESU, rồi tính chuyện đổi máy trước mốc 12/10/2027.

## Nguồn

- [Microsoft – Yêu cầu hệ thống của Windows 11](https://www.microsoft.com/vi-vn/windows/windows-11-specifications): cấu hình tối thiểu, bản cập nhật miễn phí qua Windows Update.
- [Microsoft – Bản cập nhật bảo mật mở rộng cho Windows 10](https://www.microsoft.com/vi-vn/windows/extended-security-updates): điều kiện, cách đăng ký, mốc 12/10/2027.
- [Microsoft – End of support for Windows 10](https://www.microsoft.com/en-us/windows/end-of-support): ngày ngừng hỗ trợ và ảnh hưởng tới máy.
- [Microsoft – Download Windows 11](https://www.microsoft.com/en-us/software-download/windows11): Trợ lý cài đặt, 9 GB trống, cảnh báo với máy không đạt.
- [Microsoft – Cách dùng ứng dụng Kiểm tra Tình trạng PC](https://support.microsoft.com/vi-vn/windows/experience/compatibility/how-to-use-the-pc-health-check-app): cách kiểm tra, chuyện tạm hoãn nâng cấp.
- [Microsoft – Bật TPM 2.0 trên PC](https://support.microsoft.com/vi-vn/windows/security/devicesecurity/enable-tpm-2-0-on-your-pc): lệnh `tpm.msc`, tên mục TPM trong BIOS.
- [Microsoft – Quay lại phiên bản trước của Windows](https://support.microsoft.com/vi-vn/windows/deployment/install-upgrade/go-back-to-the-previous-version-of-windows): đường bấm Quay lại, mốc 10 ngày, thứ bị gỡ và thư mục Windows.old.
- [Microsoft – Gói Chuẩn bị Cấp phép ESU, KB5126256](https://support.microsoft.com/help/5126256): gói cần có trước khi đăng ký ESU.
- [Microsoft Learn – BitLocker recovery overview](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview): những thay đổi khiến máy hỏi khóa khôi phục.
