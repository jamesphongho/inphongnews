---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Không cập nhật được Windows: cách sửa từ dễ đến khó
duong_dan: khong-cap-nhat-duoc-windows
tu_khoa: không cập nhật được Windows
mo_ta: Không cập nhật được Windows, báo mã lỗi hoặc đứng mãi ở một số phần trăm: sửa từ dung lượng, mạng, trình gỡ rối tới lệnh DISM và SFC, kèm bảng mã.
sapo: Không cập nhật được Windows thì khởi động lại, rút thiết bị cắm ngoài, xem ổ C còn trống bao nhiêu rồi chạy trình gỡ rối Windows Update. Vẫn lỗi mới dọn bộ nhớ đệm và chạy lệnh sửa tệp hệ thống.
ngay_dang: 2027-01-20
dang_luc: 2027-01-20T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn sửa lỗi không cập nhật được Windows
---
## Ghi lại mã lỗi trước đã

Vào **Cài đặt > Windows Update** (Windows 10: **Cài đặt > Cập nhật & Bảo mật > Windows Update**), chụp lại dòng báo lỗi có mã bắt đầu bằng `0x`. Mã này chỉ thẳng chỗ cần sửa, khỏi phải làm hết mọi bước.

| Mã lỗi | Microsoft cho biết hay do | Làm trước |
|---|---|---|
| `0x800f0922` | Thiếu chỗ trống hoặc lỗi thành phần | Dọn ổ C, tắt VPN |
| `0x8007000d` | Tệp cập nhật hỏng | Dọn bộ nhớ đệm |
| `0x800705b4` | Quá lâu hoặc bị ngắt giữa chừng | Xem mạng, khởi động lại |
| `0x80070005` | Thiếu quyền | Dùng tài khoản quản trị |
| `0x80248014` | Dịch vụ cập nhật không chạy | Chạy trình gỡ rối |
| `0xC1900101` | Driver không hợp | Cập nhật driver |
| `0x80070057`, `0x80080005` | Tệp hệ thống hỏng, sai cấu hình | Lệnh SFC |

Không có mã, chỉ đứng ở một số phần trăm, thì chờ thêm khi đèn ổ cứng còn nháy. Bản lớn trên máy ổ HDD có thể chạy rất lâu. Đừng rút điện trong lúc màn hình ghi đang cập nhật.

## Những việc dễ, làm hết trong 10 phút

1. Cắm sạc, chọn **Khởi động lại** (Restart), rồi bấm **Kiểm tra bản cập nhật** (Check for updates) lần nữa.
2. Rút ổ cứng rời, USB, đầu đọc thẻ, máy in.
3. Mở **Cài đặt > Thời gian & ngôn ngữ > Ngày & giờ** (Time & language > Date & time), bật đặt giờ tự động. Giờ sai cũng làm cập nhật hỏng.
4. Đang bật VPN thì ngắt.
5. Xem chỗ trống của ổ C. Lên một phiên bản Windows mới 64 bit, Microsoft yêu cầu ít nhất 20 GB trống. Bản vá hằng tháng nhẹ hơn nhưng ổ sát đáy thì vẫn lỗi.

Mạng đang đặt là kết nối tính theo lưu lượng (metered connection) thì Windows chưa tự tải bản cập nhật. Đang bắt Wi-Fi phát từ điện thoại thì đổi sang Wi-Fi nhà rồi thử lại.

## Chạy trình gỡ rối có sẵn

**Windows 11:** vào **Cài đặt > Hệ thống > Khắc phục sự cố > Trình khắc phục sự cố khác** (System > Troubleshoot > Other troubleshooters). Ở dòng **Windows Update**, bấm **Chạy** (Run).

**Windows 10:** vào **Cài đặt > Cập nhật & Bảo mật > Khắc phục sự cố** (Update & Security > Troubleshoot), bấm **Trình khắc phục sự cố bổ sung** (Additional troubleshooters), chọn **Windows Update** rồi **Chạy trình khắc phục sự cố** (Run the troubleshooter). Có máy sẽ chuyển bạn sang ứng dụng **Nhận trợ giúp** (Get Help), cứ làm theo màn hình.

Chạy xong, khởi động lại và kiểm tra bản cập nhật. Hết lỗi thì dừng ở đây.

## Vẫn không cập nhật được Windows: dọn bộ nhớ đệm

Từ đây trở đi cần tài khoản quản trị. Microsoft chỉ khuyên làm phần này khi bạn quen gõ lệnh, không quen thì nhờ người rành. Sao lưu tài liệu ra ổ rời trước khi làm.

Windows tải bản cập nhật về thư mục `SoftwareDistribution`. Tệp trong đó hỏng thì tải lại bao nhiêu lần cũng lỗi. Cách dọn là tạm dừng dịch vụ, đổi tên thư mục để Windows tự tạo cái mới:

1. Gõ `cmd` vào ô tìm kiếm, chọn **Chạy với tư cách người quản trị** (Run as administrator).
2. Gõ từng dòng, nhấn Enter và chờ xong mới gõ dòng kế:

`net stop bits`

`net stop wuauserv`

`ren %systemroot%\SoftwareDistribution SoftwareDistribution.bak`

`net start bits`

`net start wuauserv`

3. Khởi động lại máy rồi kiểm tra bản cập nhật.

Lệnh đổi tên báo từ chối truy cập thì dịch vụ chưa dừng hẳn. Gõ lại hai lệnh `net stop`, đổi tên lần nữa, xong nhớ gõ hai lệnh `net start` để bật dịch vụ trở lại. Cập nhật chạy ổn vài ngày, bạn có thể xóa thư mục đuôi `.bak` để lấy lại chỗ trống.

Lịch sử cập nhật trong Cài đặt có thể trống sau bước này, bản đã cài vẫn còn.

## Sửa tệp hệ thống bằng DISM và SFC

Vẫn trong cửa sổ lệnh quyền quản trị, máy có mạng và cắm sạc, chạy lệnh thứ nhất:

`DISM.exe /Online /Cleanup-image /Restorehealth`

Lệnh này sửa kho tệp gốc của Windows. Có lúc nó đứng ở một con số khá lâu, cứ để yên. Khi thấy báo hoàn thành thành công, chạy tiếp:

`sfc /scannow`

Lệnh thứ hai lấy tệp từ kho vừa sửa để thay những tệp hỏng. Chờ tới 100%, đóng cửa sổ, khởi động lại và cập nhật lần nữa. Làm ngược thứ tự thì SFC có thể lấy phải tệp nguồn đang hỏng.

## Hết các bước mà vẫn lỗi

- **Mã `0xC1900101`:** cập nhật driver card màn hình và mạng từ trang của hãng máy, gỡ bớt thiết bị mới gắn.
- **Máy Windows 10 báo đã mới nhất:** có thể máy không lỗi gì. Microsoft ngừng cấp bản vá miễn phí cho Windows 10 từ ngày 14/10/2025, nên máy không còn nhận bản mới như trước.
- **Máy không đủ điều kiện lên Windows 11:** đó là giới hạn phần cứng, các lệnh ở trên không đổi được.
- **Ổ cứng kêu lạ, chép tệp cũng chậm:** sao lưu ngay và kiểm tra ổ trước khi nghĩ tới cài lại Windows.

Cài lại Windows là bước cuối, chỉ làm khi đã có bản sao lưu.

## Liên quan gì tới bạn

Văn phòng có vài máy cùng lỗi một mã thì sửa xong một máy, chép lại các bước đã có tác dụng cho máy sau. Cả phòng cùng lỗi một lúc thì nghi mạng hoặc quy định của công ty, hỏi người quản lý mạng trước khi gõ lệnh.

Chọn thời điểm cũng quan trọng. Đừng bấm cập nhật lúc 4 giờ chiều ngày phải nộp tờ khai thuế hay gửi báo giá. Để tới cuối buổi, cắm sạc, đóng hết tệp rồi hãy bấm. Gọi người tới sửa thì gửi trước ảnh mã lỗi và số GB trống của ổ C, họ sẽ biết cần mang theo gì.

## Nguồn

- [Microsoft – Khắc phục sự cố khi cập nhật Windows](https://support.microsoft.com/vi-vn/windows/deployment/updates-lifecycle/troubleshoot-problems-updating-windows): bảng mã lỗi, dung lượng cần có, trình gỡ rối, dọn bộ nhớ đệm, lệnh DISM và SFC.
- [Microsoft – Luôn cập nhật PC của bạn với giờ hoạt động](https://support.microsoft.com/vi-vn/windows/deployment/updates-lifecycle/keep-your-pc-up-to-date-with-active-hours): kết nối tính theo lưu lượng, ngày Windows 10 hết hỗ trợ.
