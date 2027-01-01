---
loai: bai
chuyen_muc: vi-sao
tieu_de: Vì sao máy tính chỉ hiểu 0 và 1?
duong_dan: vi-sao-may-tinh-0-1
tu_khoa: vì sao máy tính chỉ hiểu 0 và 1
mo_ta: Vì sao máy tính chỉ hiểu 0 và 1 mà không dùng đủ 0 tới 9? Xem chữ Tí biến thành dãy số ra sao, cách đếm bằng bóng đèn và trò đếm ngón tay cho bé.
sapo: Vì sao máy tính chỉ hiểu 0 và 1? Vì con chip có hàng tỷ công tắc tí hon, mỗi cái chỉ có tắt hoặc bật. Người ta gọi tắt là 0, bật là 1, rồi ghép lại thành số, chữ, ảnh.
ti_tin: Mẹ ơi, máy tính giỏi vậy mà chỉ biết đếm tới 1 thôi hả mẹ?
ngay_dang: 2027-01-24
dang_luc: 2027-01-24T07:00+07:00
anh_alt: Ảnh bìa bài vì sao máy tính chỉ hiểu 0 và 1, có gia đình Tí Tin
---
## Bên trong máy tính có gì mà chỉ biết 0 và 1?

Mẹ dắt bé Tí Tin tới công tắc đèn phòng khách. Gạt xuống, đèn tắt. Gạt lên, đèn sáng. Chỉ có hai kiểu, chẳng có kiểu "hơi hơi bật".

Con chip trong máy tính chứa hàng tỷ công tắc như vậy, nhỏ tới mức mắt thường không thấy. Tên của chúng là **bóng bán dẫn** (transistor). Chúng không có cần gạt. Dòng điện nhỏ điều khiển cho dòng điện khác đi qua hoặc dừng lại.

Máy tính không biết số 0 hay số 1 là gì đâu. Nó chỉ có điện thấp và điện cao. Con người đặt tên cho điện thấp là 0, điện cao là 1 để dễ nói chuyện với nhau. Mỗi chỗ chứa một số 0 hoặc 1 gọi là một **bit**.

## Vì sao máy tính chỉ hiểu 0 và 1 mà không dùng đủ 0 tới 9?

Con người có mười ngón tay nên đếm tới mười rất tiện. Máy thì khác.

Thử chơi trò này. Mẹ đứng cuối phòng cầm đèn pin. Nếu chỉ có hai tín hiệu, tắt và sáng, Tí Tin đoán đúng ngay cả khi đứng xa. Nếu mẹ bắt con phân biệt mười mức sáng, từ mờ tới chói, con sẽ nhầm mức 6 với mức 7 liên tục.

Dòng điện trong chip cũng hay lên xuống một chút vì nóng, vì nhiễu. Chỉ chia hai mức thì có dao động nhẹ vẫn đọc đúng. Chia mười mức thì rất dễ nhầm. Máy làm hàng tỷ phép tính mỗi giây, nên cách nào ít nhầm và dễ làm thì thắng.

Còn một lý do nữa. Hai mức rất hợp với "đúng" và "sai". Nhà toán học người Anh George Boole đã nghĩ ra cách tính với đúng và sai từ giữa thế kỷ 19, trước khi có máy tính điện tử gần một trăm năm.

Tới thập niên 1930, Claude Shannon đem cách đó áp vào các mạch công tắc. Máy tính ngày nay vẫn chạy theo nếp ấy.

## Chỉ có 0 và 1 thì đếm tới 5 kiểu gì?

Ghép nhiều công tắc lại. Xếp ba bóng đèn thành hàng, gán cho mỗi bóng một giá trị: 4, 2, 1. Bóng nào sáng thì cộng giá trị của nó.

| Số | Bóng 4 | Bóng 2 | Bóng 1 | Viết ra |
|---|---|---|---|---|
| 0 | tắt | tắt | tắt | 000 |
| 1 | tắt | tắt | sáng | 001 |
| 2 | tắt | sáng | tắt | 010 |
| 3 | tắt | sáng | sáng | 011 |
| 4 | sáng | tắt | tắt | 100 |
| 5 | sáng | tắt | sáng | 101 |

Ba bóng đếm được từ 0 tới 7. Thêm một bóng giá trị 8 thì đếm tới 15. Tám bóng, gọi là một **byte**, đếm được từ 0 tới 255. Mỗi lần thêm một bóng, số cách xếp tăng gấp đôi.

## Chữ "Tí" biến thành 0 và 1 ra sao?

Người ta lập một bảng chung cho cả thế giới, mỗi chữ cái một con số. Bảng đó tên là **Unicode**. Máy tính không nhớ hình chữ T, nó nhớ số của chữ T.

Chữ "Tí" có hai chữ cái:

- **T** mang số 84. Đổi ra tám bóng đèn là `01010100`, vì 64 + 16 + 4 = 84.
- **í** mang số 237. Chữ có dấu nằm ngoài nhóm chữ cái tiếng Anh, nên kiểu ghi phổ biến UTF-8 dùng hai byte cho nó: `11000011 10101101`.

Ghép lại, chữ "Tí" nằm trong máy là 24 số 0 và 1:

`01010100 11000011 10101101`

Chữ "ế" còn cần tới ba byte. Vậy nên cùng một câu, viết có dấu thì tốn chỗ hơn viết không dấu một chút. Chút xíu đó không đáng gì so với một tấm ảnh, bạn cứ gõ dấu đầy đủ cho người đọc dễ hiểu.

Mở một tệp cũ thấy chữ "Phở" biến thành "Phá»Ÿ" cũng vì chuyện này. Các số 0 và 1 vẫn còn nguyên, chỉ là phần mềm đem tra nhầm bảng.

## Ảnh, nhạc, phim cũng là 0 và 1 sao?

Đúng, miễn là đổi được ra số.

- **Ảnh** là rất nhiều chấm nhỏ. Mỗi chấm ghi ba con số cho đỏ, xanh lá, xanh dương.
- **Nhạc** là độ cao thấp của sóng âm, đo hàng chục nghìn lần mỗi giây rồi ghi lại.
- **Phim** là nhiều tấm ảnh nối nhau, cộng thêm tiếng.

Cùng một dãy 0 và 1, phần mềm xem ảnh đọc ra màu, phần mềm nghe nhạc đọc ra tiếng. Phải biết dãy đó ghi cái gì thì mới mở đúng. Đuôi tệp như .jpg hay .mp3 chính là tờ nhãn báo cho máy biết.

## Liên quan gì tới bạn

Tối nay thử trò đếm bằng ngón tay với con. Úp bàn tay phải xuống bàn, ngón cái là 1, ngón trỏ 2, ngón giữa 4, ngón áp út 8, ngón út 16. Nhấc ngón nào thì cộng số đó.

1. Nhấc ngón cái và ngón giữa: 1 + 4 = 5.
2. Nhấc ngón trỏ và ngón áp út: 2 + 8 = 10.
3. Nhấc cả năm ngón: 1 + 2 + 4 + 8 + 16 = 31.

Một bàn tay đếm được tới 31 thay vì 5. Hai bàn tay thì tới 1.023. Đố con nhấc đúng số tuổi của mình.

Lần sau gặp 256, 512, 1.024 trên hộp thẻ nhớ hay quảng cáo điện thoại, bạn kể cho con nghe: đó là các số có được khi cứ nhân đôi mãi từ số 1, thêm một công tắc là thêm một lần nhân đôi.

## Nguồn

- [ASML – The basics of microchips](https://www.asml.com/en/technology/all-about-microchips/microchip-basics): bóng bán dẫn là công tắc điện tí hon, chip bằng móng tay chứa hàng tỷ cái, chip số dùng tín hiệu hai mức.
- [Bảo tàng Lịch sử Máy tính – How Do Digital Computers "Think"?](https://www.computerhistory.org/revolution/digital-logic/12/269): bit được biểu diễn bằng điện áp, chuyện George Boole và Claude Shannon.
- [Unicode – UTF-8, UTF-16, UTF-32 & BOM](https://www.unicode.org/faq/utf_bom.html): mỗi ký tự trong UTF-8 dài từ một tới bốn byte.
- [Unicode – Code Charts](https://www.unicode.org/charts/): bảng mã chung, mỗi ký tự một con số.
