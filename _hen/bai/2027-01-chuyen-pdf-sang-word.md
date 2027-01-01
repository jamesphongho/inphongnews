---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách chuyển PDF sang Word miễn phí, ít vỡ định dạng
duong_dan: chuyen-pdf-sang-word
tu_khoa: chuyển PDF sang Word
mo_ta: Cách chuyển PDF sang Word bằng chính Word hoặc Google Drive, cách nhận ra PDF chữ và PDF scan, những chỗ hay vỡ định dạng và cách sửa nhanh.
sapo: Muốn chuyển PDF sang Word, mở Word, vào Tệp > Mở, chọn file PDF rồi bấm OK. Máy không có Word hoặc file là bản scan thì tải lên Google Drive và mở bằng Google Tài liệu.
ngay_dang: 2027-01-04
dang_luc: 2027-01-04T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn chuyển PDF sang Word
---
## File của bạn là PDF chữ hay PDF scan?

Xem chỗ này trước, vì hai loại đi hai đường khác nhau.

Mở file PDF, rê chuột thử bôi đen một câu:

- **Bôi đen được từng chữ:** đây là PDF chữ, thường xuất ra từ Word, Excel hay phần mềm kế toán. Dùng Word để chuyển là gọn nhất.
- **Chuột chỉ khoanh được một ô, hoặc cả trang sáng lên như tấm ảnh:** đây là PDF scan hoặc ảnh chụp. Máy phải nhận dạng chữ trong ảnh (OCR), nên dùng Google Drive.

## Cách chuyển PDF sang Word bằng chính Word

Cách này có trong Word 2016 trở lên và Microsoft 365, trên Windows 10 lẫn 11.

1. Mở Word, vào **Tệp** (File) > **Mở** (Open).
2. Bấm **Duyệt** (Browse), tìm tới file PDF và mở nó.
3. Word báo sẽ tạo một bản sao rồi chuyển nội dung thành dạng sửa được. Bấm **OK**. File PDF gốc vẫn giữ nguyên.
4. Chờ Word chuyển xong, bấm thử vào một đoạn và gõ vài chữ. Gõ được là đạt.
5. Vào **Tệp > Lưu dưới dạng** (Save As), chọn loại **Tài liệu Word** (.docx) rồi lưu.

Trang nào mở ra mà bấm vào chỉ hiện khung ảnh thì trang đó Word không đọc được chữ. Chuyển sang cách dưới.

## Không có Word, hoặc PDF là bản scan

Google Drive nhận dạng được chữ trong PDF và ảnh, có hỗ trợ tiếng Việt. Bạn cần một tài khoản Google.

1. Mở `drive.google.com` trên máy tính, kéo file PDF vào để tải lên.
2. Bấm chuột phải vào file, chọn **Mở bằng > Google Tài liệu** (Open with > Google Docs).
3. Đợi văn bản hiện ra, đọc lướt xem có thiếu đoạn nào không.
4. Vào **Tệp > Tải xuống** (File > Download), chọn **Microsoft Word (.docx)**.

Google khuyên file nên từ 2 MB trở xuống, trang phải đặt đúng chiều, ảnh rõ và đủ sáng. Bản scan dài thì tách thành từng phần vài trang. Cách tách: mở PDF bằng Chrome hoặc Edge, bấm **Ctrl + P**, chọn **Lưu dưới dạng PDF** (Save as PDF), gõ số trang cần lấy, ví dụ `1-5`.

Kết quả OCR luôn phải dò lại với bản gốc. Xem kỹ số tiền, ngày tháng, số giấy tờ và dấu tiếng Việt, vì đọc nhầm một con số thì lướt mắt rất khó thấy.

## Vì sao chuyển xong bị vỡ định dạng?

PDF ghi lại vị trí của chữ và đường kẻ trên trang giấy. Phần lớn file không ghi đâu là một đoạn văn, đâu là một cái bảng. Khi mở, Word phải nhìn vị trí rồi đoán, nên trang càng nhiều cột, nhiều khung thì đoán càng dễ sai.

| Bạn thấy gì | Vì sao | Sửa thế nào |
|---|---|---|
| Chữ nhảy trang, xuống dòng lạ | Word ngắt dòng, ngắt trang khác bản gốc | Bấm nút **¶** ở thẻ Trang đầu, xóa dấu ngắt dòng thừa |
| Bảng lệch cột hoặc mất khung | PDF chỉ lưu bảng thành các đường kẻ rời | Kẻ bảng mới trong Word rồi chép chữ sang |
| Chú thích cuối trang nằm giữa bài | Word không nhận ra đó là chú thích | Cắt đoạn đó, chèn lại bằng thẻ Tham khảo |
| Chữ Việt thành ký tự lạ | Hay gặp ở văn bản cũ gõ bằng font TCVN3 hoặc VNI | Chép đoạn đó, đổi mã sang Unicode bằng UniKey Toolkit rồi dán lại |
| Cả trang là một tấm ảnh | File scan, hoặc trang toàn hình vẽ | Dùng Google Drive để nhận dạng chữ |

UniKey Toolkit nằm trong menu của UniKey: bấm chuột phải vào biểu tượng UniKey cạnh đồng hồ, mở công cụ, chọn mã nguồn TCVN3 hoặc VNI, mã đích Unicode, bật chuyển mã clipboard. Chuyển xong mà vẫn ra chữ lạ thì thử mã nguồn còn lại, hoặc chụp màn hình trang PDF rồi đưa ảnh lên Google Drive cho máy đọc chữ.

Chỉ cần sửa vài đoạn thì có một cách đỡ mệt hơn: mở file Word mới, chép phần chữ sang bằng **Dán chỉ giữ lại văn bản** (Keep Text Only), rồi tự canh lề. File dài vài chục trang có nhiều bảng thì nên hỏi người gửi xem còn bản Word gốc không.

## Có nên dùng trang chuyển đổi trên mạng?

Giấy tờ riêng thì đừng. CCCD, hợp đồng, bảng lương, hồ sơ bệnh án tải lên một trang lạ là bạn đã đưa bản sao cho người khác giữ, và không có cách kiểm tra họ xóa hay chưa. Hai cách trên đủ cho phần lớn trường hợp. Trong đó Word cài trên máy mở file ngay trong máy, còn Google Drive lưu file vào tài khoản của bạn.

File có mật khẩu mở thì hỏi người gửi, đừng tải lên các trang nhận gỡ mật khẩu.

## Liên quan gì tới bạn

Nhiều mẫu đơn, tờ khai của trường học và cơ quan được đăng ở dạng PDF. Trước khi chuyển, tìm quanh chỗ tải xem có sẵn bản `.doc` hoặc `.docx` không, lấy bản đó đỡ phải sửa.

Nếu chỉ cần điền rồi in, bạn có thể in PDF ra và viết tay, khỏi chuyển. Còn nếu đã chuyển, nhớ so lại từng mục với bản gốc trước khi nộp: thiếu một dòng hay nhảy số thứ tự là có thể bị trả hồ sơ. Gửi đi thì lưu lại thành PDF để máy người nhận không bị lệch chữ.

## Nguồn

- [Microsoft – Chỉnh sửa PDF](https://support.microsoft.com/vi-vn/word/training/edit-a-pdf): các bước mở PDF trong Word, file gốc không đổi, ngắt dòng có thể khác.
- [Microsoft – Mở tệp PDF trong Word](https://support.microsoft.com/vi-vn/word/opening-pdfs-in-word): vì sao bố cục bị lệch, những thành phần khó chuyển.
- [Google – Chuyển đổi tệp PDF và ảnh thành văn bản](https://support.google.com/drive/answer/176692?hl=vi): cách mở bằng Google Tài liệu, mức 2 MB, yêu cầu về ảnh.
- [Google – Tạo, xem hoặc tải một tệp xuống](https://support.google.com/docs/answer/49114?hl=vi): cách tải tài liệu về máy.
- [UniKey – Hướng dẫn sử dụng](https://www.unikey.org/support/ukmanual.html): UniKey Toolkit và cách chuyển mã clipboard.
