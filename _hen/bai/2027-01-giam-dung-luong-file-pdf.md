---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách giảm dung lượng file PDF mà chữ vẫn đọc rõ
duong_dan: giam-dung-luong-file-pdf
tu_khoa: giảm dung lượng file PDF
mo_ta: Cách giảm dung lượng file PDF mà chữ vẫn rõ. Xuất lại từ Word ở Kích thước tối thiểu, quét lại 200 dpi, bỏ trang thừa và khi nào nên gửi link Drive.
sapo: Muốn giảm dung lượng file PDF, xem nó nặng vì đâu. File xuất từ Word thì nén ảnh rồi xuất lại ở Kích thước tối thiểu. File scan thì quét lại ở 200 dpi, chữ vẫn rõ.
ngay_dang: 2027-01-08
dang_luc: 2027-01-08T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn giảm dung lượng file PDF
---
## Vì sao file PDF của bạn nặng?

Chữ gần như không tốn chỗ. Thứ làm PDF phình ra là ảnh, và font chữ nhúng kèm.

Mở file rồi thử bôi đen một câu để biết mình có loại nào:

| Cách thử | Loại file | Nên làm gì |
|---|---|---|
| Bôi đen được từng chữ, trong file có nhiều ảnh | PDF chữ kèm ảnh | Nén ảnh trong file Word gốc, xuất lại |
| Bôi đen được chữ, không có ảnh mà vẫn nặng | PDF chữ nhúng nhiều font | Xuất lại từ file gốc |
| Không bôi được chữ nào, phóng to thấy chữ rỗ | PDF toàn ảnh scan | Quét lại ở độ phân giải thấp hơn |

Trước khi nén, chép file gốc ra một bản để riêng. Ảnh đã bị nén thì không lấy lại nét cũ được.

## Giảm dung lượng file PDF khi còn bản Word

Đây là cách cho chữ nét nhất, vì chữ vẫn là chữ, chỉ có ảnh bị thu nhỏ.

1. Mở file Word, bấm vào một tấm ảnh bất kỳ. Thẻ **Định dạng ảnh** (Picture Format) hiện ra.
2. Chọn **Nén ảnh** (Compress Pictures).
3. Bỏ dấu ở ô **Chỉ áp dụng cho ảnh này** (Apply only to this picture) để nén hết ảnh trong file.
4. Chọn độ phân giải 150 ppi rồi bấm **OK**. Microsoft ghi rằng phần lớn trường hợp không cần cao hơn mức này.
5. Vào **Tệp > Xuất > Tạo Tài liệu PDF/XPS** (File > Export > Create PDF/XPS Document), bấm nút **Tạo PDF/XPS**.
6. Ở mục **Tối ưu hóa cho** (Optimize for) ngay trong hộp thoại lưu, chọn **Kích thước tối thiểu** (Minimum size), đặt tên mới rồi bấm **Phát hành** (Publish). Bản Word của bạn không hiện mục này thì cứ xuất bình thường, file vẫn nhẹ đi nhờ bước nén ảnh.

Mở file mới, phóng to 100% và đọc thử trang có ảnh. Đọc thoải mái là được. File in ra giấy khổ lớn hoặc đem in quảng cáo thì giữ bản nặng, chọn **Tiêu chuẩn** (Standard).

Làm từ PowerPoint cũng theo đường này.

## PDF là bản scan thì quét lại thế nào?

Quét lại từ giấy cho chữ rõ hơn là nén đi nén lại file cũ. Trong phần mềm của máy quét, chỉnh hai chỗ:

- **Độ phân giải** (Resolution): Epson gợi ý 96 đến 150 dpi để xem trên màn hình hoặc gửi email, 200 đến 300 dpi để in hoặc nhận dạng chữ. Giấy tờ toàn chữ thì 200 dpi là mức nên thử trước.
- **Màu:** giấy chữ đen chọn thang xám (Grayscale). Chỉ quét màu khi cần thấy con dấu đỏ hay chữ ký xanh.

Độ phân giải giảm một chút là số điểm ảnh giảm nhiều, vì nó giảm theo cả chiều ngang lẫn chiều dọc. Bảng dưới tính từ phép nhân đó, lấy bản 300 dpi làm mốc:

| Quét ở mức | Số điểm ảnh so với 300 dpi | Hợp với |
|---|---|---|
| 600 dpi | gấp 4 lần | Ảnh cũ cần phóng lớn |
| 300 dpi | 100% | In lại, nhận dạng chữ |
| 200 dpi | khoảng 44% | Hồ sơ, hợp đồng, hóa đơn |
| 150 dpi | 25% | Đọc trên màn hình |

Dung lượng thật còn tùy máy quét nén ảnh kiểu gì, nhưng thường giảm theo hướng đó. Quét xong, tìm dòng chữ nhỏ nhất trên trang và đọc thử. Không đọc được thì tăng lên một mức.

Dùng máy Mac thì mở file bằng **Xem trước** (Preview), vào **Tệp > Xuất** (File > Export), ở ô **Bộ lọc Quartz** (Quartz Filter) chọn **Giảm kích cỡ tệp** (Reduce File Size). Apple có nhắc chất lượng có thể kém bản gốc, nên lưu thành tên khác.

## Không còn file gốc, cũng không quét lại được

Hai cách sau không đụng tới độ nét:

- **Chỉ gửi trang cần:** mở PDF bằng Chrome hoặc Edge, bấm **Ctrl + P**, chọn **Lưu dưới dạng PDF** (Save as PDF), gõ số trang, ví dụ `1-3`. Bỏ được trang nào toàn ảnh là nhẹ hẳn.
- **Gửi đường link:** tải file lên Google Drive rồi chia sẻ link. Gmail cá nhân cho đính kèm tối đa 25 MB mỗi thư, lớn hơn mức đó nó tự đổi thành link Drive.

Xuất lại kiểu này đôi khi ra file nặng hơn. Thấy vậy thì giữ bản cũ.

## Khi nào đừng nén?

**File đã ký số.** Hợp đồng, hóa đơn điện tử, tờ khai có chữ ký số mà bị xuất lại hoặc nén thì chữ ký không còn hợp lệ trên bản mới. Gửi đúng file nhận được, nặng quá thì gửi link.

**Giấy tờ riêng trên trang nén lạ.** CCCD, sổ đỏ, bảng lương tải lên một trang không quen thì bạn không biết họ giữ bao lâu. Nén ảnh, quét lại, bỏ trang thừa đều làm được ngay trên máy bạn.

## Liên quan gì tới bạn

Nộp hồ sơ qua mạng hay gặp nhất là ô tải lên báo quá dung lượng. Đọc kỹ dòng ghi chú cạnh ô đó: họ cho tối đa mấy MB, tính cho một file hay cả bộ, nhận PDF hay cả ảnh. Biết con số rồi mới chọn mức nén, khỏi làm mờ giấy tờ một cách uổng phí.

Nhờ tiệm scan thì nói luôn: "quét 200 dpi, thang xám, mỗi loại giấy một file". Khi có nhiều loại giấy tờ, tách từng file vừa nhẹ vừa dễ nộp lại khi một tờ bị trả.

## Nguồn

- [Microsoft – Giảm kích cỡ tệp cho tài liệu Word](https://support.microsoft.com/vi-vn/word/reduce-the-file-size-of-your-word-documents): nén ảnh, mức 150 ppi, font nhúng làm file nặng thêm.
- [Microsoft – Chỉnh sửa PDF](https://support.microsoft.com/vi-vn/word/training/edit-a-pdf): đường vào Tạo PDF/XPS trong Word.
- [Microsoft – Lưu bản trình bày PowerPoint thành tệp PDF](https://support.microsoft.com/vi-vn/powerpoint/training/save-powerpoint-presentations-as-pdf-files): khác nhau giữa Tiêu chuẩn và Kích thước tối thiểu.
- [Microsoft – Save or convert to PDF or XPS in Office Desktop apps](https://support.microsoft.com/en-us/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps): khi nào chọn Standard, khi nào chọn Minimum size, trang nêu cho Excel, PowerPoint và vài ứng dụng khác.
- [Epson – Scan Resolution Guidelines](https://files.support.epson.com/htmldocs/wfds65/wfds65ug/source/scanners/source/scanning_software/concepts/scan_resolution_guidelines_ds1630.html): mức dpi cho từng việc.
- [Apple – Giảm kích cỡ tệp PDF trong Xem trước](https://support.apple.com/vi-vn/guide/preview/prvw1509/mac): cách làm trên máy Mac.
- [Google – Gửi tệp đính kèm với thư Gmail](https://support.google.com/mail/answer/6584?hl=vi): mức 25 MB và link Drive.
