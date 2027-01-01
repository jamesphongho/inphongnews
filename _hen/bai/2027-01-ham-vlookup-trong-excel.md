---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Hàm VLOOKUP trong Excel: cách dùng và sửa lỗi #N/A
duong_dan: ham-vlookup-trong-excel
tu_khoa: hàm VLOOKUP trong Excel
mo_ta: Hàm VLOOKUP trong Excel dò một mã rồi lấy thông tin cùng hàng. Có bảng ví dụ tính sẵn, cách sửa lỗi #N/A, khi nào dùng dấu ; và khi nào dùng XLOOKUP.
sapo: Hàm VLOOKUP trong Excel tìm một mã ở cột đầu của bảng, rồi lấy giá trị cùng hàng ở cột bạn chọn. Thêm FALSE ở cuối để tìm đúng y mã. Gặp #N/A là hàm không tìm thấy mã đó.
ngay_dang: 2027-01-24
dang_luc: 2027-01-24T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn dùng hàm VLOOKUP trong Excel
---
## Hàm VLOOKUP trong Excel viết thế nào?

Hàm cần bốn thứ, theo đúng thứ tự:

`=VLOOKUP(mã cần tìm; vùng bảng; số thứ tự cột cần lấy; FALSE)`

Lấy một bảng tự đặt làm ví dụ. Dữ liệu nằm từ ô A1 tới D5, hàng 1 là tiêu đề:

| Hàng | A: Mã NV | B: Họ tên | C: Bộ phận | D: Ngày công |
|---|---|---|---|---|
| 2 | NV01 | Trần Thị Hoa | Kế toán | 24 |
| 3 | NV02 | Lê Văn Minh | Kho | 26 |
| 4 | NV03 | Nguyễn Thu Hà | Bán hàng | 22 |
| 5 | NV04 | Phạm Quốc Bảo | Kho | 25 |

Ô F2 bạn gõ mã cần tìm là `NV03`. Kết quả của từng công thức:

| Công thức | Kết quả | Vì sao |
|---|---|---|
| `=VLOOKUP(F2;$A$2:$D$5;2;FALSE)` | Nguyễn Thu Hà | Cột thứ 2 của vùng là Họ tên |
| `=VLOOKUP(F2;$A$2:$D$5;4;FALSE)` | 22 | Cột thứ 4 là Ngày công |
| `=VLOOKUP("NV09";$A$2:$D$5;2;FALSE)` | #N/A | Không có mã NV09 trong cột A |
| `=VLOOKUP(F2;$A$2:$D$5;5;FALSE)` | #REF! | Vùng chỉ có 4 cột |

Dấu `$` giữ cho vùng bảng đứng yên khi bạn kéo công thức xuống. Quên `$` thì vùng trượt dần, mấy dòng cuối bị #N/A dù mã vẫn có. Chọn vùng trong công thức rồi nhấn **F4** là Excel tự thêm `$`. Laptop có thể phải nhấn **Fn + F4**.

## Dùng dấu ; hay dấu , trong công thức?

Tùy cài đặt vùng trên máy. Máy đặt kiểu Việt Nam dùng dấu phẩy cho số lẻ, như 7,5, nên công thức thường ngăn bằng dấu chấm phẩy. Máy để kiểu Mỹ thì ngược lại: số viết 7.5 và công thức ngăn bằng dấu phẩy.

Gõ thử `=VLOOKUP(` rồi nhìn dòng gợi ý màu nhạt hiện bên dưới. Excel ngăn các phần bằng dấu nào thì bạn gõ dấu đó. Chép công thức trên mạng về mà báo "There's a problem with this formula" thì thử đổi dấu trước tiên.

## Gặp lỗi #N/A thì dò từ đâu?

#N/A nghĩa là không tìm thấy. Nhìn bằng mắt thấy mã có đó mà hàm không thấy, hãy thử theo thứ tự này:

1. **Tìm bằng Ctrl + F.** Tự gõ mã vào ô tìm, đừng chép từ ô F2. Không ra thì mã thiếu thật, bổ sung vào bảng.
2. **Xem cột đầu của vùng.** Mã phải nằm ở cột ngoài cùng bên trái của vùng đã chọn. Tìm theo họ tên thì vùng phải bắt đầu từ cột B.
3. **Đếm khoảng trắng.** Gõ `=LEN(F2)` và `=LEN(A4)`. Cùng là NV03 mà một ô ra 4, một ô ra 5 thì có dấu cách thừa. Sửa công thức thành `=VLOOKUP(TRIM(F2);$A$2:$D$5;2;FALSE)`. Dấu cách nằm trong cột A thì phải làm sạch cột A.
4. **Xem kiểu dữ liệu.** Gõ `=ISTEXT(F2)` và `=ISTEXT(A2)`. Một bên TRUE, một bên FALSE nghĩa là bên chữ, bên số, hàm coi là khác nhau.

Với mã toàn số như 105, cột trong bảng là số mà ô tìm là chữ thì dùng `=VLOOKUP(VALUE(F2);…)`. Ngược lại, bảng là chữ mà ô tìm là số thì dùng `=VLOOKUP(F2&"";…)`. Thay dấu … bằng ba phần còn lại của công thức.

TRIM không xóa được loại khoảng trắng đặc biệt hay dính theo khi chép từ trang web. Trường hợp đó dùng `SUBSTITUTE(F2;CHAR(160);"")` thay cho `TRIM(F2)`.

Muốn thay chữ #N/A bằng lời dễ hiểu thì bọc thêm IFNA, làm sau khi đã sửa hết lỗi thật:

`=IFNA(VLOOKUP(F2;$A$2:$D$5;2;FALSE);"Chưa có mã")`

Nhiều nơi chỉ dùng IFERROR. Hàm đó che mọi loại lỗi, kể cả #REF! do đếm sai cột, nên công thức hỏng mà bạn không biết. IFNA chỉ che đúng #N/A.

## Khi nào thay FALSE bằng TRUE?

Khi tra theo khoảng, như xếp loại điểm hay bậc thưởng. Ví dụ bảng tự đặt ở H2:I5, cột H là điểm từ:

| H: Từ điểm | I: Xếp loại |
|---|---|
| 0 | Chưa đạt |
| 5 | Trung bình |
| 6,5 | Khá |
| 8 | Giỏi |

Ô K2 là 7,2. Công thức `=VLOOKUP(K2;$H$2:$I$5;2;TRUE)` trả về **Khá**, vì 6,5 là mốc lớn nhất chưa vượt quá 7,2. Điểm thấp hơn mốc đầu tiên thì ra #N/A. Cột H phải xếp từ nhỏ tới lớn. Xếp lộn xộn là kết quả sai mà Excel không báo gì.

Bỏ trống phần cuối thì Excel tự hiểu là TRUE. Vì vậy tra mã, tra tên luôn phải ghi FALSE.

## Có nên chuyển sang XLOOKUP?

Nếu máy có thì nên. XLOOKUP mặc định tìm đúng y mã, lấy được cột nằm bên trái và tự có chỗ ghi lời báo khi không thấy:

`=XLOOKUP(F2;$A$2:$A$5;$B$2:$B$5;"Chưa có mã")`

Với F2 là NV03, kết quả cũng là Nguyễn Thu Hà. Microsoft ghi rõ Excel 2016 và 2019 không có hàm này. File phải gửi cho nhiều nơi, nhất là cơ quan còn dùng Office cũ, thì VLOOKUP vẫn chắc ăn hơn.

## Liên quan gì tới bạn

Dữ liệu tiếng Việt có một cái bẫy riêng: "Hòa" và "Hoà" nhìn gần như một, nhưng dấu huyền đặt ở hai chữ khác nhau nên hàm coi là hai tên. Danh sách do nhiều người gõ rất hay dính. Trùng tên cũng phiền, vì VLOOKUP chỉ lấy người đầu tiên nó gặp. Hãy tra bằng mã nhân viên, mã hàng hoặc mã học sinh.

Số điện thoại và số CCCD bắt đầu bằng 0, gõ vào ô thường sẽ mất số 0 đầu. Định dạng cả cột thành **Văn bản** (Text) trước khi nhập, ở cả hai bảng. Làm vậy vừa giữ đủ số, vừa hết cảnh bên chữ bên số ở bước 4.

## Nguồn

- [Microsoft – Hàm VLOOKUP](https://support.microsoft.com/vi-vn/excel/functions/vlookup-function): cú pháp, TRUE và FALSE, các lỗi thường gặp.
- [Microsoft – Cách sửa lỗi #N/A](https://support.microsoft.com/vi-vn/excel/how-to-correct-a-n-a-error): khác kiểu dữ liệu, khoảng trắng thừa.
- [Microsoft – Hàm TRIM](https://support.microsoft.com/vi-vn/excel/functions/trim-function): TRIM không xóa ký tự khoảng trắng mã 160.
- [Microsoft – Hàm IFNA](https://support.microsoft.com/vi-vn/excel/functions/ifna-function): thay #N/A bằng lời báo riêng.
- [Microsoft – Hàm IFERROR](https://support.microsoft.com/vi-vn/excel/functions/iferror-function): các loại lỗi mà IFERROR che, trong đó có #REF!.
- [Microsoft – Hàm XLOOKUP](https://support.microsoft.com/vi-vn/excel/functions/xlookup-function): cú pháp, phiên bản Excel không có hàm này.
- [Microsoft Learn – Lỗi công thức khi dấu phân cách chưa đúng](https://learn.microsoft.com/vi-vn/troubleshoot/microsoft-365-apps/excel/formula-errors): dấu ngăn công thức lấy theo cài đặt vùng của Windows.
