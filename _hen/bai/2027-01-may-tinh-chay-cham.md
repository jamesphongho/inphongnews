---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Máy tính chạy chậm: tìm đúng chỗ nghẽn rồi mới sửa
duong_dan: may-tinh-chay-cham
tu_khoa: máy tính chạy chậm
mo_ta: Máy tính chạy chậm thì mở Task Manager xem CPU, bộ nhớ hay ổ đĩa đang kịch trần rồi mới sửa. Bảng dấu hiệu, việc cần làm và lúc nào nên thay linh kiện.
sapo: Máy tính chạy chậm thì đừng vội cài lại Windows. Ngay lúc máy đang ì, nhấn Ctrl + Shift + Esc mở Task Manager, xem CPU, Bộ nhớ hay Đĩa đang gần 100% rồi sửa đúng chỗ đó.
ngay_dang: 2027-01-17
dang_luc: 2027-01-17T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn tìm chỗ nghẽn khi máy tính chạy chậm
---
## Xem máy nghẽn ở đâu bằng Task Manager

Phải xem đúng lúc máy đang chậm. Đợi nó hết ì rồi mới mở thì số nào cũng đẹp.

1. Nhấn **Ctrl + Shift + Esc** để mở **Trình quản lý Tác vụ** (Task Manager). Windows 10 hiện cửa sổ nhỏ thì bấm **Xem chi tiết** (More details).
2. Ở mục **Quy trình** (Processes), nhìn các con số phần trăm trên đầu cột CPU, Bộ nhớ, Đĩa, Mạng.
3. Chờ khoảng một phút. Cột nào cứ ở sát 100% thì máy nghẽn ở đó.
4. Bấm vào đầu cột ấy để xếp ứng dụng ngốn nhiều nhất lên trên, rồi ghi lại tên.

Một cột vọt lên 100% vài giây lúc mở ứng dụng là bình thường. Chỉ tính khi nó nằm lì ở đó.

| Cột gần 100% | Bạn thường thấy | Việc làm trước |
|---|---|---|
| CPU | Quạt hú, máy nóng, gõ chữ hiện trễ | Tìm ứng dụng đứng đầu, đóng nó |
| Bộ nhớ | Đổi cửa sổ là khựng | Đóng bớt thẻ trình duyệt |
| Đĩa | Mở máy xong phải chờ rất lâu, bấm gì cũng quay vòng | Chờ cập nhật chạy xong, tắt ứng dụng tự khởi động |
| Mạng | Chỉ trang web và tải file là chậm | Máy không hỏng, xem lại Wi-Fi |
| Không cột nào cao | Chậm ở đúng một ứng dụng hoặc một trang | Cập nhật hoặc cài lại ứng dụng đó |

## Nghẽn CPU: ứng dụng nào đang chiếm máy?

Nhìn cái tên đứng đầu cột.

- **Ứng dụng bạn biết**, như trình duyệt, phần mềm dựng phim: lưu việc đang làm, bấm chuột phải, chọn **Kết thúc tác vụ** (End task). Dữ liệu chưa lưu trong ứng dụng đó sẽ mất.
- **Antimalware Service Executable:** đây là phần diệt virus có sẵn của Windows, thường lên cao khi đang quét. Để nó quét xong, đừng tắt.
- **Windows Update, Windows Modules Installer:** máy đang cài bản cập nhật. Cắm sạc, để yên một lúc rồi khởi động lại.
- **Tên lạ, lúc nào cũng ngốn CPU:** vào **Bảo mật Windows** (Windows Security) **> Bảo vệ khỏi vi-rút và mối đe dọa > Quét nhanh** (Quick scan). Phần mềm độc hại có thể ăn cả CPU lẫn ổ đĩa.

Tên nào không rõ là gì thì tra trước đã. Kết thúc nhầm thành phần của Windows có thể làm máy treo hoặc tự khởi động lại.

Laptop vừa chậm vừa nóng thì xem khe tản nhiệt có bị bụi bít, máy có đang đặt trên nệm không. Nhiều chip tự giảm tốc khi quá nóng.

## Nghẽn bộ nhớ: đóng bớt có hết không?

Đóng trình duyệt và các ứng dụng không dùng, nhìn lại con số. Máy nhanh lên thấy rõ thì đúng là thiếu RAM cho kiểu làm việc của bạn.

Việc ít tốn kém là mở ít thẻ hơn và gỡ tiện ích trình duyệt thừa. Ngày nào cũng sát trần dù đã đóng bớt thì mới nên tính tới nâng RAM.

## Nghẽn ổ đĩa: ca làm máy tính chạy chậm nhất

Trong Task Manager, sang thẻ **Hiệu suất** (Performance), bấm vào mục Đĩa. Windows ghi ngay ổ của bạn là **SSD** hay **HDD**. Windows 10 bản cũ có thể chưa hiện chữ này, khi đó tra theo tên ổ ở góc phải.

- **Ổ HDD, cứ mở máy là Đĩa 100%:** ổ loại này đọc ghi chậm, vài ứng dụng cùng đòi dữ liệu là nghẽn. Tắt ứng dụng tự khởi động sẽ đỡ. Muốn hết hẳn thì chuyển Windows sang ổ SSD.
- **Ổ SSD mà vẫn 100% kéo dài:** xem ứng dụng nào đứng đầu cột Đĩa. Đang đồng bộ hay chép file thì chờ. Không có lý do rõ thì cập nhật Windows và driver, rồi quét virus.
- **Ổ C gần đầy:** dung lượng trống quá ít cũng làm máy ì, dọn bớt rồi đo lại.

**Chép tài liệu quan trọng ra ổ khác ngay** nếu máy vừa chậm vừa có tiếng lạch cạch, hoặc mở file hay báo lỗi. Đó có thể là ổ sắp hỏng, mọi cách tăng tốc để sau.

## Tắt thứ tự chạy khi mở máy

Cài thêm ứng dụng nào, danh sách khởi động cùng Windows có thể dài thêm một dòng. Đây là chỗ đáng dọn nhất trên máy dùng vài năm.

1. Trong Task Manager, mở mục **Ứng dụng khởi động** (Startup apps). Windows 10 gọi là **Khởi động** (Startup).
2. Nhìn cột mức ảnh hưởng, ưu tiên những dòng ghi **Cao** (High).
3. Bấm chuột phải vào thứ không cần ngay khi mở máy, chọn **Vô hiệu hóa** (Disable).
4. Khởi động lại máy.

Tắt ở đây không gỡ ứng dụng, cần thì bạn vẫn mở tay như thường. Giữ lại phần mềm diệt virus, bộ gõ tiếng Việt, driver âm thanh và bàn di chuột.

## Làm hết rồi vẫn chậm thì sao?

1. **Khởi động lại** (Restart) nếu máy đã chạy nhiều ngày.
2. Chạy **Windows Update**, xem cả phần cập nhật tùy chọn.
3. Trên laptop, vào **Cài đặt > Hệ thống > Nguồn & pin** (Windows 10 là **Nguồn & ngủ**), xem **Chế độ nguồn** (Power mode) có đang để tiết kiệm pin không. Chế độ hiệu suất cao làm máy nóng và hao pin hơn.
4. Gỡ các phần mềm "tăng tốc máy tính", "dọn RAM". Chúng chạy nền và chiếm thêm tài nguyên.

Microsoft cũng nói thẳng: máy cũ, phần cứng lỗi thời thì các bước này có thể không cải thiện nhiều, khi đó nâng cấp máy mới là cách lâu dài.

Cài lại Windows để cuối cùng. Máy nghẽn vì ổ HDD hay thiếu RAM thì cài lại cũng không đổi được phần cứng, cài ứng dụng trở vào là dễ chậm như cũ.

## Liên quan gì tới bạn

Câu thợ hay nói là "máy yếu rồi, cài lại Win với thêm RAM đi". Bạn có thể tự kiểm câu đó. Lập một tờ ghi ba lần đo, ví dụ lúc mới mở máy, giữa buổi sáng và khi đang mở Excel cùng Zalo. Mỗi lần ghi bốn số CPU, Bộ nhớ, Đĩa và tên ứng dụng đứng đầu.

Ví dụ ba lần đều thấy Đĩa 100% mà Bộ nhớ chỉ 60% thì thêm RAM không giúp được mấy, hỏi thợ về SSD. Thấy Bộ nhớ 95% cả ba lần thì lời khuyên thêm RAM là đúng.

## Nguồn

- [Microsoft – Mẹo cải thiện hiệu suất PC trong Windows](https://support.microsoft.com/vi-vn/windows/experience/performance-optimization/tips-to-improve-pc-performance-in-windows): Task Manager, quét phần mềm độc hại, chế độ nguồn, giới hạn của máy cũ.
- [Microsoft – Configure Startup applications in Windows](https://support.microsoft.com/en-us/windows/experience/startup-boot/configure-startup-applications-in-windows): tắt ứng dụng khởi động, ý nghĩa mức ảnh hưởng Cao, Thấp.
- [Windows Insider Blog – Windows 10 Insider Preview Build 18898](https://blogs.windows.com/windows-insider/2019/05/15/announcing-windows-10-insider-preview-build-18898/): Task Manager hiện loại ổ trong thẻ Hiệu suất.
- [Microsoft Learn – Troubleshoot performance issues](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-performance-issues): Antimalware Service Executable là phần diệt virus của Windows.
