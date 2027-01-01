---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách kiểm tra máy tính có virus không bằng công cụ có sẵn
duong_dan: kiem-tra-may-tinh-co-virus
tu_khoa: kiểm tra máy tính có virus không
mo_ta: Cách kiểm tra máy tính có virus không bằng Bảo mật Windows. Khi nào quét nhanh, quét toàn bộ, quét ngoại tuyến, đọc kết quả và việc cần làm nếu dính.
sapo: Để kiểm tra máy tính có virus không, mở Bảo mật Windows, chọn Bảo vệ khỏi mối đe dọa & vi-rút rồi bấm Quét nhanh. Vẫn nghi thì quét toàn bộ, sau đó quét ngoại tuyến.
ngay_dang: 2027-01-29
dang_luc: 2027-01-29T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn kiểm tra máy tính có virus không
---
## Dấu hiệu nào đáng nghi?

Microsoft liệt kê mấy dấu hiệu: máy tự nhiên chậm hẳn, pin tụt nhanh, dữ liệu mạng tăng bất thường, quảng cáo bật lên lung tung, mở trang này lại nhảy sang trang khác.

Một dấu hiệu riêng lẻ chưa nói lên điều gì. Máy chậm có thể do ổ đầy. Nhưng hai, ba thứ đến cùng lúc, nhất là ngay sau khi cài một phần mềm lạ, thì nên quét ngay.

Có một ca giả rất hay gặp: trang web hiện ô đỏ "Máy bạn nhiễm 5 virus", kèm số điện thoại hoặc nút tải. Trang web không quét được máy bạn. Đóng thẻ đó lại, đừng gọi, đừng tải. Không đóng được thì nhấn **Ctrl + Shift + Esc**, chọn trình duyệt rồi bấm **Kết thúc tác vụ** (End task).

## Cách kiểm tra máy tính có virus không bằng Bảo mật Windows

Công cụ này có sẵn trong Windows 10 và 11, không phải cài.

1. Bấm **Start**, gõ `Windows Security`, mở **Bảo mật Windows**.
2. Chọn **Bảo vệ khỏi mối đe dọa & vi-rút** (Virus & threat protection).
3. Kéo xuống phần cập nhật (Virus & threat protection updates), bấm **Kiểm tra bản cập nhật** (Check for updates) để máy nhận ra các loại mới.
4. Kéo lên, bấm **Quét nhanh** (Quick scan).

Xong, máy ghi số tệp đã quét và số mối đe dọa. Ghi 0 mà máy vẫn lạ thì bấm **Tùy chọn quét** (Scan options) để chọn kiểu sâu hơn:

| Kiểu quét | Làm gì | Khi nào chọn |
|---|---|---|
| Quét nhanh | Xem những chỗ hay bị nhất | Kiểm tra thường ngày |
| Quét toàn bộ (Full scan) | Xem mọi tệp và chương trình | Có dấu hiệu lạ, quét nhanh không ra |
| Quét tùy chỉnh (Custom scan) | Chỉ xem thư mục bạn chọn | USB, file vừa tải về |
| Quét ngoại tuyến (Offline scan) | Khởi động lại, quét khi Windows chưa chạy | Diệt rồi lại hiện, hoặc nghi virus ẩn |

Quét toàn bộ có thể mất nhiều giờ nếu ổ lớn và nhiều file nén. Cắm sạc, đóng bớt ứng dụng, để chạy buổi tối.

Thấy ghi một phần mềm diệt virus khác đang quản lý thì Bảo mật Windows đã tự nhường chỗ. Mở phần mềm đó lên quét, đừng chạy hai cái song song.

## Quét ngoại tuyến cần chuẩn bị gì?

Khi Windows đang chạy, có loại mã độc biết cách giấu mình. Quét ngoại tuyến chạy lúc Windows chưa nạp nên chúng khó trốn hơn.

**Trước khi bấm**, lưu hết file đang mở vì máy sẽ khởi động lại. Ổ đĩa có mã hóa BitLocker thì tìm sẵn khóa khôi phục ở `aka.ms/myrecoverykey`, hoặc tạm ngưng BitLocker như Microsoft hướng dẫn: mở Control Panel, vào **BitLocker Drive Encryption**, chọn **Suspend protection** ở ổ C. Bỏ qua bước này, máy có thể khởi động lại rồi đòi khóa mà bạn không có. Quét xong nhớ vào lại chỗ đó bấm **Resume protection**. Máy không có mục này, như nhiều máy bản Home, thì cứ tìm sẵn khóa.

1. Ở **Tùy chọn quét**, chọn **quét ngoại tuyến** của Microsoft Defender, bấm **Quét ngay** (Scan now).
2. Bấm **Quét** (Scan), rồi **Có** (Yes) để máy khởi động lại. Lượt quét mất khoảng 15 phút, rồi máy tự vào lại Windows.
3. Mở Bảo mật Windows, xem kết quả trong **Lịch sử bảo vệ** (Protection history).

Máy Windows dùng chip ARM không chạy được kiểu quét này. Bấm quét mà máy không làm gì thì có thể môi trường phục hồi của Windows đang bị tắt, nên nhờ người rành xem giúp.

## Muốn có thêm một ý kiến thứ hai

Hai công cụ sau cũng của Microsoft, dùng kèm phần mềm diệt virus đang có:

- **Microsoft Safety Scanner:** tải từ trang Microsoft Learn, mở lên, chọn kiểu quét. Mỗi bản chỉ dùng được 10 ngày, lần sau phải tải bản mới. Xóa file là hết, không để lại gì trong danh sách ứng dụng.
- **MSRT (Công cụ Loại bỏ Phần mềm Độc hại):** Windows Update thường đã tải về và cho chạy ngầm. Muốn tự quét, nhấn **Windows + R**, gõ `mrt`, nhấn Enter. Lệnh này mở tệp `mrt.exe` trong thư mục System32. Máy báo không tìm thấy thì tải bản riêng từ trang của Microsoft. Nó chỉ tìm một số loại phổ biến, nên kết quả sạch ở đây chưa đủ để yên tâm.

## Máy báo có virus thì làm gì?

1. Ngắt Wi-Fi, rút USB và ổ cứng rời.
2. Trong kết quả quét, chọn **Cách ly** (Quarantine) hoặc **Loại bỏ** (Remove), rồi bấm **Bắt đầu hành động** (Start actions). Đừng chọn **Cho phép** (Allow) nếu không chắc.
3. Khởi động lại, quét ngoại tuyến thêm một lượt.
4. Dùng một máy khác hoặc điện thoại để đổi mật khẩu email, ngân hàng, mạng xã hội. Đổi ngay trên máy đang nhiễm thì mật khẩu mới cũng có thể bị lấy.

Vẫn hiện lại sau khi quét ngoại tuyến, hoặc tài liệu bị đổi đuôi và không mở được, thì dừng ở đó. Tắt máy, mang tới nơi sửa tin cậy. Nói rõ bạn cần giữ dữ liệu nào, và hỏi họ có cài lại Windows từ bộ cài của Microsoft không. Khi khôi phục, lấy bản sao lưu có từ trước ngày bị nhiễm.

Quét sạch cả mà quảng cáo vẫn bật, hãy xem trong trình duyệt: gỡ tiện ích lạ, rồi tắt quyền gửi thông báo của các trang không quen.

## Liên quan gì tới bạn

Hai đường lây dễ gặp ở Việt Nam là USB đem đi in và file gửi qua Zalo. USB vừa cắm ở tiệm photo về, đừng bấm đúp vào file ngay. Mở File Explorer, bấm chuột phải vào ổ USB, chọn **Quét bằng Microsoft Defender** (Scan with Microsoft Defender). Windows 11 không thấy dòng này thì bấm **Hiện thêm tùy chọn** (Show more options). Thấy thư mục trong USB tự nhiên biến thành biểu tượng lối tắt thì càng phải quét trước khi mở.

File tên kiểu "hóa đơn", "giấy mời làm việc" mà đuôi là `.exe` hoặc file nén có mật khẩu thì gọi điện hỏi người gửi đã. Tài khoản của họ có thể đang bị người khác cầm.

Còn nếu máy từng cài công cụ kích hoạt Windows, Office không bản quyền, hãy quét toàn bộ một lượt tối nay. Mấy công cụ đó thường bắt bạn tắt diệt virus khi cài, nên có gì đi kèm cũng lọt vào.

## Nguồn

- [Microsoft – Bảo vệ khỏi mối đe dọa và vi rút trong ứng dụng Bảo mật Windows](https://support.microsoft.com/vi-vn/windows/security/threat-malware-protection/virus-and-threat-protection-in-the-windows-security-app): các kiểu quét, cập nhật, chỗ xem kết quả.
- [Microsoft – Cách bắt đầu quét vi rút trong Microsoft Defender](https://support.microsoft.com/vi-vn/defender/how-to-start-a-scan-for-viruses-or-malware-in-microsoft-defender): dấu hiệu máy có thể bị nhiễm.
- [Microsoft Learn – Microsoft Defender Offline scan](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-offline): thời gian 15 phút, lưu ý BitLocker, máy chip ARM.
- [Microsoft Learn – Microsoft Safety Scanner](https://learn.microsoft.com/en-us/defender-endpoint/safety-scanner-download): chỗ tải, hạn 10 ngày.
- [Microsoft – Windows Malicious Software Removal Tool](https://www.microsoft.com/en-us/download/details.aspx?id=9905): phạm vi của MSRT, cách nhận qua Windows Update.
- [Microsoft – Công cụ xóa phần mềm gây hại KB890830](https://support.microsoft.com/vi-vn/servicing/os/windows/2021/01/remove-specific-prevalent-malware-with-windows-malicious-software-removal-tool-kb890830): chỗ nằm của tệp `mrt.exe`.
- [Microsoft Learn – BitLocker operations guide](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/operations-guide): cách tạm ngưng và bật lại BitLocker.
- [Microsoft – Troubleshoot problems with detecting and removing malware](https://support.microsoft.com/en-us/defender/troubleshoot-problems-with-detecting-and-removing-malware): virus hiện lại, quét lâu, khôi phục từ bản sao lưu.
