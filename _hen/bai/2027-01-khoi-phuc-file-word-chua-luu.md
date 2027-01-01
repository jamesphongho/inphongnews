---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách khôi phục file Word chưa lưu khi máy tắt đột ngột
duong_dan: khoi-phuc-file-word-chua-luu
tu_khoa: khôi phục file Word chưa lưu
mo_ta: Cách khôi phục file Word chưa lưu sau cúp điện, treo máy hoặc lỡ bấm Không lưu. Tìm trong Document Recovery, mục Tài liệu Chưa lưu và file .asd.
sapo: Để khôi phục file Word chưa lưu, mở lại Word và xem khung Phục hồi Tài liệu bên trái. Không thấy thì vào Tệp > Thông tin > Quản lý Tài liệu > Khôi phục Tài liệu Chưa lưu.
ngay_dang: 2027-01-31
dang_luc: 2027-01-31T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn khôi phục file Word chưa lưu
---
## Word có giữ lại bài của bạn không?

Thường là có một phần. Trong lúc bạn gõ, Word định kỳ cất một bản phòng hờ, gọi là **Tự động Khôi phục** (AutoRecover). Máy tắt ngang thì bản đó vẫn nằm trên ổ.

Bản phòng hờ dừng ở lần cất gần nhất. Word cất 10 phút một lần mà điện cúp ở phút thứ 9 thì mất khoảng 9 phút gõ cuối. Còn nếu tính năng này bị tắt từ trước thì không có gì để lấy.

Tìm đường nào trước tùy vào chuyện đã xảy ra:

| Chuyện gì xảy ra | Bắt đầu từ |
|---|---|
| Cúp điện, treo máy, Word tự tắt | Cách 1 |
| File mới, chưa đặt tên, lỡ bấm Không lưu | Cách 2 |
| File đã có tên, sửa thêm rồi đóng mà không lưu | Cách 3 |
| Các cách trên đều trống | Cách 4 |

Các bước dưới đây dùng cho Word trên Windows, bản 2016 tới Microsoft 365.

## Cách 1: mở lại Word và đợi khung phục hồi

1. Mở Word như bình thường. Lúc khởi động, nó tự tìm các bản phòng hờ.
2. Nhìn bên trái cửa sổ. Có khung **Phục hồi Tài liệu** (Document Recovery) thì bấm vào bản ghi chữ **[Recovered]** hoặc có giờ mới nhất.
3. Đọc lướt phần cuối bài xem còn tới đâu.
4. Vào **Tệp** (File) **> Lưu Dưới dạng** (Save As), lưu thành file `.docx` với **tên mới**.

Bản Microsoft 365 có thể mở thẳng file phục hồi kèm một thanh thông báo ở trên đầu. Bấm **Lưu** trên thanh đó.

Khung có nhiều bản thì mở từng bản ra so, lưu bản đủ nhất rồi mới đóng khung.

## Cách 2: khôi phục file Word chưa lưu lần nào

Dành cho file còn mang tên Document1, bạn lỡ bấm **Không lưu** (Don't Save).

1. Mở Word, tạo một trang trắng để thấy menu.
2. Vào **Tệp > Thông tin** (Info) **> Quản lý Tài liệu** (Manage Document) **> Khôi phục Tài liệu Chưa lưu** (Recover Unsaved Documents).
3. Một cửa sổ mở ra với danh sách file. Tên file thường là câu đầu của bài hoặc một dãy lạ, nên xem theo ngày giờ.
4. Chọn file, bấm **Mở** (Open), rồi bấm **Lưu Dưới dạng** trên thanh ở đầu trang.

Làm càng sớm càng tốt. Chỗ này là nơi cất tạm, Word không giữ mãi.

## Cách 3: file đã có tên nhưng quên lưu phần mới

1. Mở lại chính file đó.
2. Vào **Tệp > Thông tin**.
3. Cạnh **Quản lý Tài liệu**, tìm dòng có ghi **(khi tôi đóng mà không lưu)**, tiếng Anh là *when I closed without saving*. Bấm vào.
4. Bấm **So sánh** (Compare) để xem hai bản khác nhau chỗ nào. Đúng bản cần thì bấm **Khôi phục** (Restore).

Khôi phục sẽ ghi đè lên bản đã lưu. Chưa chắc thì chép file gốc ra một bản trước.

File nằm trên OneDrive thì bấm vào tên file ở trên cùng cửa sổ Word, chọn **Lịch sử Phiên bản** (Version History) để mở các bản cũ.

## Cách 4: tự tìm file .asd trong máy

Bản phòng hờ của Word có đuôi `.asd`. Đôi khi file còn mà Word không tự mở.

1. Nhấn **Windows + R**, dán dòng dưới rồi nhấn Enter:

`%appdata%\Microsoft\Word`

2. Xem trong đó có file `.asd` nào đúng ngày giờ không. Không có thì nhấn Windows + R lần nữa, dán dòng này:

`%localappdata%\Microsoft\Office\UnsavedFiles`

3. Thấy file thì **chép nó ra màn hình nền** trước, giữ nguyên bản gốc.
4. Trong Word, vào **Tệp > Mở > Duyệt** (Browse), đổi ô loại file thành **Tất cả Tệp** (All Files), chọn file vừa chép và mở.
5. Lưu lại thành `.docx`.

Hai thư mục đều trống thì gõ `.asd` vào ô tìm kiếm của Windows, rồi thử thêm `.wbk`. Đuôi `.wbk` là bản sao dự phòng, chỉ có nếu bạn từng bật tùy chọn luôn tạo bản sao dự phòng.

Cả bốn cách đều không ra thì nhiều khả năng Word chưa kịp cất bản nào. Xem nốt **Thùng rác** một lần. Vẫn trống thì nên gõ lại ngay khi còn nhớ, phần mềm cứu dữ liệu cũng khó lấy lại thứ Word chưa kịp cất.

## Chỉnh 1 phút để lần sau không mất

1. Vào **Tệp > Tùy chọn** (Options) **> Lưu** (Save).
2. Đánh dấu dòng lưu thông tin Tự động Khôi phục, đổi số phút thành **5**.
3. Đánh dấu cả dòng giữ lại bản phục hồi cuối cùng khi đóng mà không lưu. Cách 2 và 3 sống nhờ dòng này.
4. Bấm OK.

Người dùng Microsoft 365 lưu file vào OneDrive thì bật nút **Tự động Lưu** (AutoSave) ở góc trên bên trái. Word lưu vài giây một lần. File đuôi `.doc` đời cũ không dùng được tính năng này, lưu lại thành `.docx` trước.

Tự động Khôi phục không thay được việc lưu. Microsoft vẫn khuyên nhấn **Ctrl + S** thường xuyên.

## Liên quan gì tới bạn

Có một ca giống mất file nhưng file vẫn còn: bạn mở thẳng file Word từ Zalo hoặc email, sửa cả buổi, bấm Lưu, rồi tìm không thấy. File đã lưu, thường là nằm trong thư mục tạm của ứng dụng kia. Mở Word, vào **Tệp > Mở > Gần đây** (Recent), bấm vào tên file rồi lưu ngay sang thư mục Tài liệu.

Từ lần sau, tải file về máy, đặt lại tên rồi mới mở ra sửa. Nhà hay cúp điện mùa nóng mà dùng máy bàn thì đặt số phút xuống 5 và nhấn Ctrl + S mỗi khi xong một đoạn. Laptop còn pin đỡ cho lúc mất điện, máy bàn thì tắt ngay.

## Nguồn

- [Microsoft Learn – How to recover unsaved Word documents](https://learn.microsoft.com/en-us/troubleshoot/microsoft-365-apps/word/recover-lost-unsaved-corrupted-document): khung Phục hồi Tài liệu, thư mục chứa bản phòng hờ, file .asd và .wbk.
- [Microsoft – Khôi phục phiên bản cũ hơn của tệp Word](https://support.microsoft.com/vi-vn/word/recover-an-earlier-version-of-a-word-file): Khôi phục Tài liệu Chưa lưu, bản đóng mà không lưu.
- [Microsoft – Help protect your files in case of a crash](https://support.microsoft.com/en-us/office/collab-files/help-protect-your-files-in-case-of-a-crash): chỉnh số phút, giữ bản phục hồi cuối.
- [Microsoft – What is AutoSave?](https://support.microsoft.com/en-us/office/collab-files/what-is-autosave): điều kiện dùng Tự động Lưu, lịch sử phiên bản.
