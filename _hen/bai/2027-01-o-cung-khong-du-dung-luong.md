---
loai: bai
chuyen_muc: vi-sao
tieu_de: Vì sao ổ cứng không nhận đủ dung lượng ghi trên vỏ?
duong_dan: o-cung-khong-du-dung-luong
tu_khoa: vì sao ổ cứng không nhận đủ dung lượng
mo_ta: Vì sao ổ cứng không nhận đủ dung lượng như trên vỏ? Ổ 1 TB vào Windows còn 931 GB là do hai cách đếm. Có bảng đối chiếu và cách nhận ra ổ có vấn đề.
sapo: Vì sao ổ cứng không nhận đủ dung lượng? Vì hai bên đếm khác nhau. Hãng tính 1 GB là 1 tỷ byte, Windows tính theo bội số 1.024. Ổ 1 TB hiện 931 GB là đủ hàng, không mất gì.
ti_tin: Bố ơi, hộp ghi 1.000 mà máy báo có 931, ai ăn mất của mình mấy chục GB vậy bố?
ngay_dang: 2027-01-10
dang_luc: 2027-01-10T19:00+07:00
anh_alt: Ảnh bìa bài vì sao ổ cứng không nhận đủ dung lượng, có gia đình Tí Tin
---
## Ai lấy mất mấy chục GB của Tí Tin?

Bé Tí Tin cắm cái ổ 1 TB mới mua vào máy, thấy ghi có 931 GB nên tưởng bị lấy bớt. Không ai lấy cả. Bố dẫn con ra chợ để giải thích.

Trên sạp có một rổ 120 trái cam. Cô bán hàng người Hà Nội đếm mỗi chục 10 trái, nói rổ này có 12 chục. Bác bán hàng ở miền Tây quen đếm "chục mười hai", nói rổ này có 10 chục. Tí Tin nghe xong hoảng: "Mất 2 chục rồi!"

Nhưng rổ cam vẫn đủ 120 trái. Hai người chỉ dùng hai cái "chục" to nhỏ khác nhau.

Ổ cứng cũng vậy. Hãng làm ổ và Windows đếm cùng một đống dữ liệu, bằng hai cái "GB" khác nhau.

## Vì sao ổ cứng không nhận đủ dung lượng khi cắm vào Windows?

Đơn vị nhỏ để đếm dữ liệu là byte. Một chữ cái không dấu như chữ A thường tốn 1 byte.

- **Hãng làm ổ** đếm theo số tròn: 1 GB là 1.000.000.000 byte.
- **Windows** nhân theo 1.024 ba lần: 1 GB là 1.073.741.824 byte.

Cái "GB" của Windows to hơn khoảng 7%. Cùng số byte mà đem chia cho cái to hơn thì ra con số nhỏ hơn.

Vì sao lại là 1.024? Máy tính đếm bằng các số 2 nhân với nhau. Nhân mười số 2 thì được 1.024, rất gần 1.000, nên ngày xưa dân máy tính gọi luôn là "kilo" cho tiện.

Sau này người ta đặt tên riêng cho cách đếm đó là GiB, đọc là gi-bi-bai. Windows vẫn quen ghi là GB.

## Ổ của bạn phải hiện bao nhiêu mới đúng?

In-Phong tính sẵn. Lấy số byte ghi trên vỏ chia cho 1.073.741.824:

| Trên vỏ ghi | Windows hiện khoảng | Trông như thiếu |
|---|---|---|
| 128 GB | 119 GB | 9 GB |
| 256 GB | 238 GB | 18 GB |
| 512 GB | 477 GB | 35 GB |
| 1 TB | 931 GB | 69 GB |
| 2 TB | 1.863 GB (1,81 TB) | 137 GB |

Ổ càng lớn, khoảng chênh trông càng to, nhưng tỷ lệ vẫn vậy. Lệch 1 GB so với bảng là bình thường, do làm tròn.

Muốn tính nhẩm ổ khác thì lấy số GB trên vỏ nhân 0,93. Ổ 500 GB nhân 0,93 ra 465 GB.

Máy Mac và iPhone đời mới đếm giống hãng làm ổ, nên cùng ổ 1 TB đó cắm vào máy Mac sẽ thấy gần 1 TB. Vẫn là cái ổ ấy.

## Sao ổ C còn nhỏ hơn cả số trong bảng?

Vì trong ổ còn vài ngăn nhỏ được để riêng. Nhà mới xây cũng có chỗ cho cầu thang, hộp điện, đâu phải mét vuông nào cũng kê giường được.

- Một ngăn nhỏ giữ đồ để bật máy.
- Một ngăn khôi phục để sửa Windows khi hỏng.
- Có máy hãng chia sẵn thành ổ C và ổ D, cộng hai ổ lại mới ra con số trong bảng.

Muốn xem hết các ngăn, nhờ người lớn bấm chuột phải vào nút **Start**, chọn **Quản lý Đĩa** (Disk Management). Chỉ nhìn thôi nhé. Trong đó có nút **Format** và **Delete Volume**, bấm nhầm là mất sạch dữ liệu.

## Khi nào thì thiếu thật?

| Bạn thấy | Có thể là | Làm gì |
|---|---|---|
| Khớp bảng trên | Đủ hàng | Yên tâm dùng |
| Ổ 1 TB, This PC chỉ hiện khoảng 465 GB | Còn một khoảng chưa chia, hoặc đã chia hai ổ | Xem Quản lý Đĩa có phần ghi **Unallocated** (Chưa phân bổ) không |
| Mua ổ 1 TB, Quản lý Đĩa báo cả ổ là 477 GB | Giao nhầm loại 512 GB | Mang hộp ra chỗ bán đổi |
| USB ghi 2 TB, bé xíu, chép nhiều thì tệp hỏng | USB giả dung lượng | Ngừng dùng, chép dữ liệu còn đọc được ra |

Loại cuối khó nhận ra nhất. Nó lừa máy tính báo đủ 2 TB, nhưng chỗ chứa thật chỉ có một chút, chép quá mức là tệp cũ bị đè mất. Nhìn con số trong Windows sẽ không phát hiện được. Cách thử: lúc USB còn trống, chép video vào tới khi gần đầy, rút ra cắm lại, rồi mở thử các tệp chép lúc đầu, lúc giữa và sau cùng. Có tệp không mở được thì nên đem trả. Đừng xóa bản gốc trên máy trước khi thử xong.

## Liên quan gì tới bạn

Mua ổ cứng, USB hay laptop, cắm vào xem ngay tại quầy. Mở **File Explorer**, chọn **This PC**, bấm chuột phải vào ổ, chọn **Thuộc tính** (Properties). Dòng **Dung lượng** (Capacity) ghi cả số byte lẫn số GB. Nhìn số byte, bạn sẽ thấy hãng không bớt của mình.

Con nhà bạn học tới phép chia thì cho con làm thử: 1.000.000.000.000 chia 1.073.741.824. Ra 931 là con vừa tự tìm được thủ phạm.

## Nguồn

- [Apple – Cách đo dung lượng lưu trữ trên các thiết bị Apple](https://support.apple.com/vi-vn/102119): hãng làm ổ đếm theo hệ thập phân, số byte của 1 GB ở hai cách đếm.
- [NIST – Prefixes for binary multiples](https://physics.nist.gov/cuu/Units/binary.html): GB và GiB, vì sao có chuyện 1.024 gọi là kilo.
- [Microsoft DevBlogs – Why does Explorer use the term KB instead of KiB?](https://devblogs.microsoft.com/oldnewthing/20090611-00/?p=17933): File Explorer đếm theo 1.024 mà vẫn ghi KB.
- [Samsung Members – How to spot fake microSD cards](https://community.samsung.com/ph/conversations/others/how-to-spot-fake-microsd-cards-when-buying-online/r1_5586709): thẻ nhớ giả dung lượng ghi đè lên dữ liệu cũ, USB giả cũng cùng kiểu.
