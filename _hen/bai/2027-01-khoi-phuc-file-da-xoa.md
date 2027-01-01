---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách khôi phục file đã xóa trên máy tính Windows
duong_dan: khoi-phuc-file-da-xoa
tu_khoa: khôi phục file đã xóa trên máy tính
mo_ta: Khôi phục file đã xóa trên máy tính: ngừng chép thêm vào ổ, xem Thùng rác, OneDrive, bản sao lưu, rồi mới tới công cụ Windows File Recovery của Microsoft.
sapo: Muốn khôi phục file đã xóa trên máy tính, ngừng lưu và cài thêm vào ổ đó ngay, rồi mở Thùng rác, bấm chuột phải vào file và chọn Khôi phục. Không có thì tìm trong OneDrive và bản sao lưu.
ngay_dang: 2027-01-27
dang_luc: 2027-01-27T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn khôi phục file đã xóa trên máy tính
---
## Muốn khôi phục file đã xóa trên máy tính, ngừng ghi vào ổ trước

Khi xóa file, Windows chỉ đánh dấu chỗ đó là trống. Nội dung cũ thường vẫn còn, cho tới khi có thứ khác ghi đè lên. Bạn dùng máy càng nhiều, cơ hội lấy lại càng ít.

- Ngừng tải file, cài ứng dụng, chép phim vào ổ vừa mất file.
- Đừng chạy dọn ổ đĩa, đừng chống phân mảnh, đừng định dạng lại ổ.
- File nằm trên USB hay thẻ nhớ thì rút ra, cất đó, chưa chép thêm gì.

Xong việc này rồi mới tìm, theo thứ tự từ dễ tới khó:

| File bị xóa kiểu nào | Tìm ở đâu trước |
|---|---|
| Nhấn Delete trên ổ trong máy | Thùng rác |
| Nằm trong thư mục OneDrive | Thùng rác của OneDrive trên web |
| Shift + Delete, hoặc đã đổ Thùng rác | Bản sao lưu, rồi Windows File Recovery |
| Xóa trên USB, thẻ nhớ | Windows File Recovery, các ổ này thường không qua Thùng rác |
| Còn file nhưng lỡ lưu đè nội dung | Phiên bản trước |

## Bước 1: tìm trong Thùng rác

1. Bấm đúp **Thùng rác** (Recycle Bin) trên màn hình nền.
2. Gõ một phần tên file vào ô tìm kiếm ở góc phải, hoặc xếp theo ngày xóa.
3. Bấm chuột phải vào file, chọn **Khôi phục** (Restore).

File quay về đúng thư mục cũ. Không nhớ thư mục nào thì nhìn cột vị trí gốc trước khi bấm.

Không thấy file thì cũng nên tìm trong cả máy một lần. Nhiều khi file chỉ bị kéo nhầm sang thư mục bên cạnh. Mở File Explorer, chọn **PC này** (This PC), gõ tên file hoặc đuôi như `*.xlsx`.

## Bước 2: tìm trong OneDrive

Nhiều máy Windows để thư mục Tài liệu và Màn hình nền trong OneDrive mà chủ máy không để ý. Cứ thử, kể cả khi bạn nghĩ mình không dùng.

1. Mở `onedrive.com`, đăng nhập bằng tài khoản Microsoft đang dùng trên máy.
2. Chọn **Thùng rác** (Recycle bin) ở cột bên trái.
3. Đánh dấu file, bấm **Khôi phục**.

Tài khoản cá nhân giữ file đã xóa 30 ngày. Tài khoản cơ quan, trường học là 93 ngày nếu quản trị viên không đổi.

File vẫn còn mà nội dung bị lưu đè thì bấm chuột phải vào file trên web, chọn **Lịch sử phiên bản** (Version history) và lấy lại bản cũ. Microsoft ghi các bản cũ được giữ 30 ngày.

## Bước 3: tìm trong bản sao lưu của Windows

Cách này chỉ có tác dụng nếu trước đó máy đã bật **Lịch sử Tệp** (File History) hoặc có sao lưu. Kiểm tra mất chưa tới một phút:

1. Cắm ổ cứng rời từng dùng để sao lưu, nếu có.
2. Mở File Explorer, tới thư mục **từng chứa** file.
3. Bấm chuột phải vào thư mục, chọn **Khôi phục các phiên bản trước** (Restore previous versions). Windows 11 có thể giấu dòng này trong **Hiện thêm tùy chọn**.
4. Chọn bản có ngày trước lúc xóa.
5. Bấm mũi tên cạnh nút Khôi phục, chọn **Khôi phục về** (Restore to) và trỏ sang một thư mục khác.

Chọn "Khôi phục về" vì bấm thẳng Khôi phục sẽ thay thư mục hiện tại bằng bản cũ, Microsoft ghi rõ không hoàn tác được.

Danh sách trống nghĩa là máy chưa từng sao lưu. Sang bước 4.

## Bước 4: dùng Windows File Recovery

Đây là công cụ miễn phí của Microsoft, chạy bằng lệnh, có trên Microsoft Store. Nó cần Windows 10 bản 2004 trở lên hoặc Windows 11, và chỉ tìm trên ổ gắn với máy, không tìm trên mạng hay đám mây.

Đọc hai điều này trước:

- **File mất nằm ở ổ C và rất quan trọng thì đừng cài gì thêm.** Cài ứng dụng cũng là ghi vào ổ C. Tắt máy và đem tới nơi chuyên cứu dữ liệu.
- **Phải lưu kết quả sang ổ khác.** Chỉ có một ổ thì cắm USB hoặc ổ cứng rời.

Cách làm, ví dụ file Word mất ở ổ D và USB mang tên E:

1. Mở Microsoft Store, cài **Windows File Recovery** của Microsoft.
2. Bấm Start, gõ tên đó, mở lên và bấm **Có** (Yes) khi được hỏi quyền.
3. Gõ lệnh dưới đây, nhấn Enter, rồi gõ `Y` để bắt đầu:

`winfr D: E: /regular /n *.docx`

4. Chờ quét xong, mở ổ E, tìm thư mục có tên bắt đầu bằng `Recovery_`.

Nhớ một phần tên file thì thay `*.docx` bằng `*hopdong*`, kết quả sẽ gọn hơn. Đường dẫn có dấu cách thì đặt trong ngoặc kép. File mất đã lâu, ổ đã định dạng lại, hoặc USB, thẻ nhớ kiểu FAT, exFAT thì đổi `/regular` thành `/extensive`. Chế độ này chạy lâu hơn.

File cứu được có thể mở không lên vì đã bị ghi đè một phần.

Ổ SSD khó hơn ổ HDD. Khi xóa file, Windows báo luôn cho SSD biết vùng nào không cần nữa (lệnh TRIM), và ổ có thể tự dọn sạch vùng đó dù bạn chưa chép gì thêm. Laptop đời mới hầu hết dùng SSD, nên ba bước đầu đáng trông cậy hơn bước này.

## Khi nào nên dừng lại?

Dừng ngay và rút ổ nếu ổ kêu lạch cạch, lúc nhận lúc không, hoặc Windows đòi định dạng lại. Quét thêm chỉ làm ổ hỏng nặng hơn. Lúc này cần nơi chuyên cứu dữ liệu.

Hỏi họ ba câu trước khi giao ổ: có gửi danh sách file cứu được để xem trước không, không cứu được thì tính phí thế nào, dữ liệu của mình được xóa khi nào. Đừng để ai cài lại Windows lên ổ đó.

Cẩn thận với các phần mềm "khôi phục 100%" trên mạng. Không công cụ nào lấy lại được phần đã bị ghi đè.

## Liên quan gì tới bạn

Trước khi loay hoay với lệnh, nghĩ xem file đó từng đi qua đâu. Hợp đồng, bảng lương, ảnh thẻ hay được gửi qua Zalo hoặc email ít nhất một lần. Mở cuộc trò chuyện với người nhận, xem mục file đã gửi, hoặc nhờ họ gửi lại. Cách này thường nhanh nhất.

Lấy lại được rồi, cắm một ổ cứng rời và bật **Lịch sử Tệp** trong **Bảng điều khiển > Hệ thống và Bảo mật**. Lần sau lỡ tay, bạn chỉ cần tới bước 3.

## Nguồn

- [Microsoft – Phục hồi tệp Windows](https://support.microsoft.com/vi-vn/windows/experience/backup-recovery/windows-file-recovery): vì sao phải ngừng dùng máy, cú pháp `winfr`, chọn chế độ quét.
- [Microsoft – Sao lưu và khôi phục bằng Lịch sử Tệp](https://support.microsoft.com/vi-vn/windows/experience/backup-recovery/backup-and-restore-with-file-history): khôi phục phiên bản trước, cách bật sao lưu.
- [Microsoft – Khôi phục các tệp đã xóa khỏi OneDrive](https://support.microsoft.com/vi-vn/onedrive/restore-your-onedrive-files): Thùng rác OneDrive, thời hạn 30 và 93 ngày.
- [Microsoft – Restore a previous version of a file stored in OneDrive](https://support.microsoft.com/en-us/onedrive/restore-a-previous-version-of-a-file-stored-in-onedrive): lịch sử phiên bản.
- [Microsoft Learn – Apps can send TRIM and Unmap hints](https://learn.microsoft.com/en-us/windows/compatibility/new-api-allows-apps-to-send-trim-and-unmap-hints): Windows gửi lệnh TRIM cho ổ SSD khi xóa file.
- [Microsoft Learn – How to recover unsaved Word documents](https://learn.microsoft.com/en-us/troubleshoot/microsoft-365-apps/word/recover-lost-unsaved-corrupted-document): bản Windows tối thiểu để chạy công cụ.
