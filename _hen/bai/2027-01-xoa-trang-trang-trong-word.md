---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách xóa trang trắng trong Word, kể cả trang không xóa được
duong_dan: xoa-trang-trang-trong-word
tu_khoa: xóa trang trắng trong Word
mo_ta: Muốn xóa trang trắng trong Word, nhấn Ctrl + Shift + 8 để hiện dấu ẩn rồi xóa đúng thứ gây ra nó. Có cách cho trang trắng sau bảng, sau ngắt mục.
sapo: Để xóa trang trắng trong Word, nhấn Ctrl + Shift + 8 cho hiện các dấu ẩn, rồi xóa dấu đoạn hoặc dấu ngắt trang nằm trên trang đó. Trang trắng sau bảng thì thu dấu đoạn cuối còn cỡ chữ 1.
ngay_dang: 2027-01-09
dang_luc: 2027-01-09T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn xóa trang trắng trong Word
---
## Vì sao có trang trắng mà bấm Backspace không hết?

Trang đó không trống. Nó chứa những dấu mà Word giấu đi: dấu xuống dòng, dấu ngắt trang, dấu ngắt mục. Bấm Backspace khi con trỏ đứng sai chỗ thì không chạm được vào chúng.

Nên việc đầu tiên là cho chúng hiện ra:

1. Nhấn **Ctrl + Shift + 8**, hoặc bấm nút **¶** ở thẻ **Trang đầu** (Home).
2. Kéo tới trang trắng và xem trên đó có gì.

Các dấu này không in ra giấy. Xem xong nhấn lại tổ hợp phím đó để ẩn.

| Thấy trên trang trắng | Nghĩa là | Làm gì |
|---|---|---|
| Một hoặc nhiều dấu ¶ | Các dòng trống do nhấn Enter | Bôi đen rồi nhấn Delete |
| Dòng "Page Break" (Ngắt Trang) | Có người đã nhấn Ctrl + Enter | Bấm vào dòng đó, nhấn Delete |
| Dòng "Section Break" (Ngắt Mục) | Tài liệu chia thành nhiều phần | Xem mục về ngắt mục bên dưới |
| Chỉ một dấu ¶ ngay sau cái bảng | Dấu đoạn bắt buộc của Word | Thu nhỏ, không xóa được |

## Cách xóa trang trắng trong Word ở giữa bài

Với dấu ¶ và dấu ngắt trang, xóa xong là chữ phía sau dồn lên ngay. Nếu trang có nhiều thứ lặt vặt, chọn cả trang một lần cho nhanh:

1. Bấm chuột vào trang muốn bỏ.
2. Nhấn **Ctrl + G**.
3. Trong ô nhập số trang, gõ `\page` rồi nhấn Enter. Word bôi đen toàn bộ trang đó.
4. Đóng hộp thoại, nhìn lại vùng bôi đen, rồi nhấn **Delete**.

Bước 4 phải nhìn kỹ. Lệnh này chọn tất cả những gì nằm trên trang, kể cả chữ và hình. Lỡ tay thì nhấn **Ctrl + Z** để lấy lại.

## Trang trắng cuối cùng, nằm sau bảng

Đây là ca làm nhiều người bực nhất. Word luôn giữ một dấu đoạn ở cuối tài liệu và không cho xóa. Bảng kéo sát đáy trang thì dấu đoạn ấy không còn chỗ, rớt sang trang mới.

Xóa không được thì làm cho nó nhỏ lại để nằm vừa trang trước:

1. Nhấn **Ctrl + Shift + 8** cho hiện dấu đoạn.
2. Bôi đen dấu ¶ trên trang trắng.
3. Bấm vào ô cỡ chữ, gõ `1`, nhấn Enter.

Trang trắng biến mất là được. Chưa hết thì bấm chuột phải vào dấu đoạn, chọn **Đoạn văn** (Paragraph), đưa khoảng cách trước, sau về 0 và giãn dòng về Đơn (Single).

Vẫn còn thì thu hẹp bảng lại một chút: bỏ bớt dòng trống trong ô, hoặc giảm chiều cao một hàng. Microsoft còn gợi ý giảm lề dưới trong **Bố trí** (Layout) **> Lề** (Margins) **> Lề tùy chỉnh**, nhưng cách này đổi cả hình dáng trang nên để sau cùng.

## Trang trắng do ngắt mục thì đừng xóa vội

Dấu ngắt mục giữ cài đặt riêng của từng phần: trang dọc hay ngang, lề, đầu trang, cách đánh số trang. Xóa nó giữa tài liệu, phần trước có thể mang định dạng của phần sau. Lưu một bản sao của file rồi hãy làm.

- **Trang trắng ở cuối tài liệu:** đặt con trỏ ngay trước dấu ngắt mục, nhấn Delete.
- **Trang trắng ở giữa:** giữ dấu ngắt, chỉ đổi kiểu sang loại không sang trang. Chọn dấu ngắt mục, vào **Bố trí > Ngắt** (Breaks), chọn **Liên tục** (Continuous).

Loại **Trang lẻ** (Odd Page) và **Trang chẵn** (Even Page) cố ý chừa một trang để chương mới luôn mở ở mặt giấy đã định. Luận văn, sách in hai mặt hay dùng kiểu này, khi đó trang trắng là đúng.

Khó tìm dấu ngắt thì vào thẻ **Xem** (View), chuyển sang **Nháp** (Draft). Mọi dấu ngắt hiện thành một đường kẻ ngang có chữ.

## Đã xóa hết dấu mà trang trắng vẫn còn?

- Dấu ¶ có ô vuông nhỏ bên cạnh: đoạn đó đang bật **Ngắt trang trước** (Page break before). Bấm chuột phải, mở cài đặt Đoạn văn, sang thẻ **Đường và Ngắt Trang** (Line and Page Breaks), bỏ dấu chọn.
- Trên màn hình đủ trang mà in ra thừa tờ: xem bản xem trước khi in. Có thể máy in đang chọn khổ giấy khác khổ của file.
- Cần nộp gấp: lúc in hoặc xuất PDF, chỉ chọn các trang cần, ví dụ gõ `1-3`. Trang trắng vẫn nằm trong file nhưng người nhận không thấy.

## Liên quan gì tới bạn

Văn bản hành chính ở Việt Nam có quy định về lề, tính tới tháng 1/2027 vẫn áp dụng. Phụ lục I của Nghị định 30/2020/NĐ-CP ghi lề trên và lề dưới từ 20 đến 25 mm. Gặp trang trắng sau bảng chữ ký mà bạn kéo lề dưới xuống 0,3 inch (gần 8 mm) như ví dụ trên trang Microsoft, văn thư có thể trả lại.

Với công văn, tờ trình, hợp đồng theo mẫu cơ quan, làm theo thứ tự này: thu dấu đoạn cuối về cỡ 1, bỏ dòng trống trong bảng, và giữ nguyên lề. Gửi đi thì xuất PDF, vì file Word mở ở máy thiếu phông chữ có thể nhảy dòng và đẻ lại đúng trang trắng bạn vừa xóa.

## Nguồn

- [Microsoft – Loại bỏ ngắt trang hoặc phần trống trong Word](https://support.microsoft.com/vi-vn/word/remove-blank-page-section-break): dấu đoạn cuối, cỡ chữ 1, ngắt trang, ngắt mục, chế độ Nháp.
- [Microsoft – Delete a page in Word](https://support.microsoft.com/en-us/word/delete-a-page-in-word): chọn cả trang bằng `\page`.
- [VCCI – Phụ lục Nghị định 30/2020/NĐ-CP về công tác văn thư](https://vanban.vcci.com.vn/hm_content/uploads/van-ban/ND_30-2020-ND-CP_Phu_luc.pdf): quy định lề trang văn bản hành chính.
