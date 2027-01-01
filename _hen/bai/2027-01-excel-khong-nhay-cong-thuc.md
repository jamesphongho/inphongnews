---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Excel không nhảy công thức: 5 nguyên nhân và cách sửa
duong_dan: excel-khong-nhay-cong-thuc
tu_khoa: Excel không nhảy công thức
mo_ta: Excel không nhảy công thức thường do chế độ tính thủ công, ô định dạng Text hoặc đang hiện công thức. Bảng nhận ra từng ca và cách sửa, từ dễ tới khó.
sapo: Excel không nhảy công thức thì nhấn F9 trước. Số đổi ngay là file đang ở chế độ tính thủ công, vào Công thức, Tùy chọn Tính toán, chọn Tự động. Số không đổi thì xem ô có bị định dạng Text không.
ngay_dang: 2027-01-12
dang_luc: 2027-01-12T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn sửa lỗi Excel không nhảy công thức
---
## Excel không nhảy công thức: bạn đang gặp ca nào?

Nhấn **F9** một cái rồi nhìn ô bị lỗi. Chỉ bước này đã tách được ca hay gặp nhất với bốn ca còn lại.

| Bạn thấy gì | Nguyên nhân | Xem mục |
|---|---|---|
| Sửa số, kết quả đứng yên, nhấn F9 mới đổi | Đang tính thủ công | 1 |
| Mọi ô trong trang đều hiện `=SUM(...)` | Đang bật chế độ hiện công thức | 2 |
| Chỉ một ô hay một cột hiện `=SUM(...)` | Ô đó định dạng Text | 3 |
| Công thức chạy nhưng ra 0 hoặc thiếu | Số đang lưu dưới dạng chữ | 4 |
| Ra 0, góc dưới có chữ Circular References | Công thức tự trỏ vào chính nó | 5 |

Các bước dưới đây dùng cho Excel trên máy tính Windows, từ bản 2016 tới Microsoft 365.

## 1. File đang để chế độ tính thủ công

Bình thường Excel tính lại mỗi khi bạn đổi số. Người làm file nặng hay chuyển sang tính thủ công cho đỡ lag, rồi quên trả về.

1. Mở thẻ **Công thức** (Formulas).
2. Bấm **Tùy chọn Tính toán** (Calculation Options).
3. Chọn **Tự động** (Automatic).

Sửa thử một số. Kết quả đổi theo ngay là xong.

Cài đặt này áp cho mọi file đang mở trong Excel, nên một file để thủ công có thể làm các file khác đứng theo. Hôm sau lại bị thì để ý xem bạn mở file nào đầu tiên.

Muốn giữ tính thủ công vì file quá nặng cũng được, chỉ cần nhớ nhấn **F9** trước khi đọc số. Nhấn **Ctrl + Alt + F9** thì Excel tính lại mọi công thức trong các file đang mở.

## 2. Cả trang hiện công thức thay vì kết quả

Nhấn **Ctrl + `** (phím dấu huyền, nằm ngay trên phím Tab). Hoặc vào **Công thức**, bấm **Hiển thị công thức** (Show Formulas) để tắt.

Ca này dễ nhận vì các cột tự giãn rộng ra. Tắt đi, cột trở về như cũ, dữ liệu không mất gì.

## 3. Một ô cứ hiện nguyên chữ =SUM

Ô đó đang mang định dạng **Text**, nên Excel coi công thức là một dòng chữ.

1. Chọn ô, nhấn **Ctrl + 1**, chọn **General**, bấm OK.
2. Nhấn **F2** rồi **Enter**. Thiếu bước này ô vẫn đứng im, vì Excel chưa đọc lại nội dung.

Cả một cột dài thì khỏi bấm F2 từng ô. Bôi đen cột, chọn định dạng General, rồi vào **Dữ liệu** (Data) **> Văn bản thành Cột** (Text to Columns) và bấm **Finish** ngay.

Ô đã là General mà vẫn hiện chữ thì nhìn lên thanh công thức. Có dấu nháy đơn `'` hoặc dấu cách đứng trước dấu `=` thì xóa nó đi.

## 4. Công thức chạy mà tổng ra 0 hoặc thiếu

Số trong ô trông như số nhưng Excel đang giữ dưới dạng chữ. Hàm SUM bỏ qua những ô đó mà không báo gì, nên tổng bị hụt. Dấu hiệu là số nằm lệch trái và có tam giác xanh ở góc ô.

Chọn các ô bị lỗi, bấm biểu tượng cảnh báo hiện bên cạnh, chọn **Convert to Number** (Chuyển thành Số).

Không thấy biểu tượng thì thêm một cột phụ. Ví dụ số nằm ở cột E, gõ vào F2:

`=VALUE(E2)`

Kéo công thức xuống hết cột, rồi chép và dán dạng giá trị (Paste Special > Values) đè lên cột cũ. Giữ lại một bản sao của file trước khi dán đè.

Ra lỗi `#VALUE!` nghĩa là trong ô còn thứ khác. Thường là chữ "đ", dấu cách, hoặc dấu chấm phân cách hàng nghìn mà máy bạn không hiểu. Dùng **Ctrl + H** để xóa ký tự thừa trước. Nhớ bôi đen đúng cột đó, không thì Excel thay trên cả trang.

## 5. Công thức tự trỏ vào chính nó

Ví dụ ô F3 chứa `=SUM(A3:F3)`. F3 nằm trong vùng cần cộng nên Excel không tính xong được, và trả về 0 hoặc số cũ.

1. Vào **Công thức**, bấm mũi tên ở **Kiểm tra Lỗi** (Error Checking), chọn **Tham chiếu Vòng** (Circular References).
2. Bấm vào địa chỉ ô được liệt kê, sửa vùng tính để bỏ chính ô đó ra, ở đây là `=SUM(A3:E3)`.
3. Làm tiếp tới khi góc dưới màn hình hết chữ Tham chiếu Vòng (Circular References).

Đừng bật tính lặp (iterative calculation) chỉ để tắt cảnh báo. Lỗi vẫn còn đó, số ra lại càng khó tin.

## Vẫn không được thì kiểm tra gì nữa?

- **Gõ công thức là báo lỗi ngay:** thử đổi dấu phẩy thành dấu chấm phẩy, `=IF(A1>5;"Đạt";"Chưa")`. Dấu ngăn cách tùy vào thiết lập vùng của Windows, nên công thức chép trên mạng có thể không hợp máy bạn.
- **Lấy số từ file khác mà số cũ:** mở cả file nguồn lên, nhấn Ctrl + Alt + F9.
- **Chỉ file này bị:** mở một file mới, gõ thử `=1+1`. File mới chạy tốt thì Excel không hỏng, cứ dò lại năm mục trên.

## Liên quan gì tới bạn

Ca số 4 rất hay gặp khi chép sao kê ngân hàng hoặc bảng xuất từ phần mềm bán hàng. Người Việt viết 1.500.000, còn máy đặt vùng tiếng Anh coi dấu chấm là dấu thập phân, nên cả cột thành chữ. Nguy hơn là 1.500 bị hiểu thành một phẩy năm mà không báo lỗi gì.

Trước khi gửi bảng lương hay bảng công nợ, làm một phép thử 10 giây: bôi đen các ô tiền, bỏ dòng tiêu đề ra, rồi nhìn thanh trạng thái dưới cùng. Chỉ thấy **Count** mà không có **Sum** nghĩa là Excel chưa coi ô nào là số.

Có Sum vẫn chưa chắc đủ, vì nó cũng bỏ qua ô chữ y như hàm SUM. Bấm chuột phải vào thanh đó, bật thêm **Numerical Count** (đếm ô số). Count hơn Numerical Count bao nhiêu thì bấy nhiêu ô đang là chữ.

## Nguồn

- [Microsoft – Change formula recalculation in Excel](https://support.microsoft.com/en-us/excel/change-formula-recalculation-iteration-or-precision-in-excel): chế độ Tự động, Thủ công, các phím F9, phạm vi áp dụng.
- [Microsoft – How to avoid broken formulas in Excel](https://support.microsoft.com/en-us/excel/how-to-avoid-broken-formulas-in-excel): ô định dạng Text, Text to Columns, dấu ngăn cách.
- [Microsoft – Hiển thị hoặc ẩn công thức](https://support.microsoft.com/vi-vn/excel/display-or-hide-formulas): bật tắt Hiển thị công thức.
- [Microsoft – Convert numbers stored as text to numbers](https://support.microsoft.com/en-us/excel/convert-numbers-stored-as-text-to-numbers-in-excel): chuyển chữ thành số, hàm VALUE.
- [Microsoft – Excel status bar options](https://support.microsoft.com/en-us/excel/excel-status-bar-options): Count, Numerical Count và Sum trên thanh trạng thái.
- [Microsoft – Loại bỏ hoặc cho phép tham chiếu vòng trong Excel](https://support.microsoft.com/vi-vn/excel/remove-or-allow-a-circular-reference-in-excel): cách tìm và sửa tham chiếu vòng.
