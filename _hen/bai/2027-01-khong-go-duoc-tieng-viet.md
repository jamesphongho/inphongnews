---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Không gõ được tiếng Việt trên máy tính: cách sửa
duong_dan: khong-go-duoc-tieng-viet
tu_khoa: không gõ được tiếng Việt
mo_ta: Không gõ được tiếng Việt trên máy tính: xem biểu tượng V hay E, kiểu gõ, bảng mã, hai bộ gõ chạy chồng, rồi sửa riêng cho Word, Chrome, Zalo.
sapo: Không gõ được tiếng Việt thì nhìn biểu tượng UniKey ở góc phải. Đang là chữ E thì bấm vào để đổi sang V, chọn bảng mã Unicode và đúng kiểu gõ Telex hoặc VNI.
ngay_dang: 2027-01-14
dang_luc: 2027-01-14T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn khi không gõ được tiếng Việt trên máy tính
---
## Gõ thử trong Notepad để biết mình gặp ca nào

Mở Notepad, gõ `tieengs Vieetj` nếu quen Telex, hoặc `tie6ng1 Vie6t5` nếu quen VNI. Kết quả nói lên khá nhiều.

| Notepad hiện | Nguyên nhân hay gặp | Cách sửa |
|---|---|---|
| Nguyên `tieengs Vieetj` | Bộ gõ tắt hoặc chưa chạy | Bật lại bộ gõ |
| Gõ Telex ra chữ thường, gõ số lại có dấu | Đang chọn nhầm kiểu VNI | Đổi kiểu gõ |
| Chữ lạ như "tiÕng ViÖt" | Chọn nhầm bảng mã cũ | Đổi về Unicode |
| Nhân đôi chữ, nhảy dấu loạn | Hai bộ gõ cùng chạy | Chỉ giữ một bộ gõ |
| "tiếng Việt" đúng, sang Word hay Chrome mới sai | Lỗi riêng của ứng dụng đó | Xem phần từng ứng dụng |

## Không gõ được tiếng Việt với UniKey, EVKey

Làm lần lượt, xong mỗi bước thì gõ lại vào Notepad.

1. Tìm biểu tượng bộ gõ ở góc phải thanh tác vụ, bấm mũi tên **^** nếu nó bị giấu. Không thấy đâu thì bộ gõ chưa chạy, mở lại từ tệp `UniKeyNT.exe` hoặc `EVKey64.exe`.
2. UniKey hiện chữ **E** là đang tắt tiếng Việt. Bấm chuột trái một cái cho thành **V**.
3. Mở bảng điều khiển của UniKey, mục **Kiểu gõ** chọn Telex hoặc VNI, mục **Bảng mã** chọn **Unicode**. Với EVKey thì bấm chuột phải vào biểu tượng để chọn hai mục này.
4. Xem lại phím chuyển. UniKey dùng **Ctrl + Shift** hoặc **Alt + Z** để bật tắt. Lỡ tay chạm Ctrl + Shift là tiếng Việt tắt giữa chừng mà bạn không biết. Bị hoài thì đổi sang Alt + Z.
5. Đánh dấu **Khởi động cùng Windows** để hôm sau bật máy là có.

Bản 4.6 của UniKey nhớ trạng thái bật tắt theo từng ứng dụng. Chrome gõ được mà cửa sổ khác thì không, hãy bấm sang cửa sổ kia rồi bật V ở đó.

Chỉ tải từ [unikey.org](https://www.unikey.org/) hoặc [evkeyvn.com](https://evkeyvn.com/). Tác giả UniKey ghi rõ unikey.org là trang chính thức duy nhất. Bộ gõ đọc được mọi phím bạn bấm, kể cả mật khẩu, nên bản tải từ chỗ khác là rủi ro lớn.

## Hai bộ gõ chạy cùng lúc

Windows có sẵn bàn phím tiếng Việt. Khi nó hoạt động cùng UniKey, mỗi phím bị xử lý hai lần, chữ dễ bị nhân đôi hoặc mất dấu.

Nhìn cạnh đồng hồ xem đang là ENG hay VIE. Nhấn **Windows + phím cách** để chuyển bàn phím. Dùng UniKey hay EVKey thì để **ENG**. Hai phần mềm đó cũng không nên mở cùng nhau, hãy tắt hẳn một cái.

Không muốn bị chuyển nhầm nữa thì gỡ bàn phím thừa. Windows 11 vào **Cài đặt > Thời gian & ngôn ngữ > Ngôn ngữ & khu vực** (Time & language > Language & region), bấm dấu ba chấm cạnh ngôn ngữ, chọn **Tùy chọn ngôn ngữ** (Language options), rồi xóa bàn phím không dùng ở mục **Bàn phím** (Keyboards). Windows 10 vào **Cài đặt > Thời gian & ngôn ngữ > Ngôn ngữ**, bấm vào tên ngôn ngữ rồi chọn **Tùy chọn** (Options).

## Gõ bằng bộ gõ có sẵn của Windows

Máy cơ quan không cho cài phần mềm thì dùng cách này. Windows 10 từ bản 1903 và Windows 11 có sẵn bàn phím Telex và VNI.

1. Vào đúng trang ngôn ngữ nói trên, bấm **Thêm ngôn ngữ** (Add a language), chọn **Vietnamese**.
2. Mở **Tùy chọn ngôn ngữ** của tiếng Việt, bấm **Thêm bàn phím** (Add a keyboard).
3. Chọn **Vietnamese Telex**, hoặc **Vietnamese Number Key-based** nếu quen VNI.
4. Nhấn **Windows + phím cách** để chuyển sang bàn phím vừa thêm.

Máy báo chỉ cho phép một ngôn ngữ thì mở **Tùy chọn ngôn ngữ** của ngôn ngữ đang có rồi thêm bàn phím Telex ngay tại đó. Danh sách xếp bàn phím của ngôn ngữ đang chọn lên đầu, sau đó theo bảng chữ cái.

Đừng nhầm với bàn phím tên **Vietnamese** không có chữ Telex. Loại đó đặt ă, â, ê, ô ở hàng phím số nên gõ Telex không ra dấu. Khi gõ Telex của Windows, chữ đang gõ dở có thể hiện gạch chân. Đó là cách nó hiển thị, máy không hỏng.

## Chỉ sai trong Word, Chrome, Zalo

**Word và Excel.** Chữ "i" tự thành "I", chữ vừa gõ bị đổi thành từ khác là do tính năng tự sửa lỗi tiếng Anh. Vào **File > Options > Proofing > AutoCorrect Options** (Tệp > Tùy chọn > Soát lỗi), bỏ dấu ở ô **Replace text as you type**. Còn chữ hiện thành ô vuông hoặc ký hiệu lạ khi mở file cũ thì file đó gõ bằng mã TCVN3 hay VNI. Cần cài đúng phông cũ hoặc chuyển mã, bộ gõ của bạn không sai.

**Chrome, Edge.** UniKey sửa lỗi gõ trên trình duyệt từ bản 4.3 RC3 (năm 2018). Máy còn bản cũ hơn thì cập nhật. Sai riêng ở thanh địa chỉ thì gõ từ khóa trong ô tìm kiếm của trang Google, hoặc thử EVKey vì bộ gõ này có phần xử lý riêng cho thanh địa chỉ.

**Zalo trên máy tính.** Trang trợ giúp Zalo nêu hai nguyên nhân: Zalo đã cũ hoặc máy chưa có bộ gõ. Cập nhật Zalo, thoát hẳn rồi mở lại. Trong lúc gấp, gõ sẵn ở Notepad rồi dán sang.

**Chỉ sai trong phần mềm chạy quyền quản trị** như một số phần mềm kế toán: đóng bộ gõ, bấm chuột phải vào tệp của nó, chọn **Run as administrator**. Windows không cho ứng dụng quyền thường can thiệp vào cửa sổ quyền cao hơn.

## Vẫn không được thì dừng ở đâu?

Khởi động lại máy, chỉ mở một bộ gõ và Notepad. Gõ tiếng Anh cũng sai, có phím không ăn hoặc tự nhảy chữ thì bàn phím đang hỏng, cắm thử bàn phím USB khác. Bàn phím khác gõ tốt thì bạn biết phải sửa gì.

## Liên quan gì tới bạn

Gõ mật khẩu mà cứ báo sai, hãy nghĩ tới bộ gõ trước khi bấm quên mật khẩu. Chữ "aa" có thể đã thành "â", "ww" thành "ư" mà ô mật khẩu chỉ hiện dấu chấm. Chuyển UniKey sang E rồi gõ lại.

Điền hồ sơ dịch vụ công, hóa đơn hay tên người nhận cũng nên để bảng mã Unicode. Gõ bằng bảng mã cũ, máy bạn nhìn vẫn đúng nhờ phông, còn bên nhận mở ra toàn ký hiệu lạ.

## Nguồn

- [UniKey – Trang chính thức](https://www.unikey.org/): trang duy nhất của tác giả, lịch sử sửa lỗi trình duyệt.
- [UniKey – Hướng dẫn sử dụng](https://www.unikey.org/support/ukmanual.html): trạng thái V và E, phím chuyển, kiểu gõ, bảng mã.
- [UniKey – Blog](https://www.unikey.org/blog.html): bản 4.6 nhớ tiếng Việt theo từng ứng dụng.
- [EVKey – Trang chủ](https://evkeyvn.com/): tên tệp chạy, cách chọn kiểu gõ, phần sửa lỗi trên trình duyệt.
- [Microsoft – Quản lý ngôn ngữ và bàn phím trong Windows](https://support.microsoft.com/vi-vn/windows/hardware/input-devices/manage-the-language-and-keyboard-input-layout-settings-in-windows): thêm, gỡ, chuyển bàn phím.
- [Microsoft – What was new in 19H1](https://learn.microsoft.com/en-us/previous-versions/windows-insider/archive/new-in-19H1): bàn phím Telex và VNI có sẵn.
- [Zalo – Những lỗi thường gặp và cách khắc phục](https://help.zalo.me/huong-dan/chuyen-muc/moi-bat-dau/nhung-loi-thuong-gap-tren-zalo-va-cach-khac-phuc/): lỗi gõ tiếng Việt trên Zalo PC.
- [UniKey – Tự động chạy với quyền admin](https://www.unikey.org/autostart-admin.html): cách cho UniKey chạy quyền quản trị mỗi lần mở máy.
- [Microsoft – Turn on or off automatic bullets or numbering in Word](https://support.microsoft.com/en-us/word/turn-on-or-off-automatic-bullets-or-numbering-in-word): đường vào AutoCorrect Options.
- [Microsoft – AutoCorrect features in Excel](https://support.microsoft.com/en-us/excel/autocorrect-features-in-excel): ô tắt tự thay chữ, áp dụng chung cho các ứng dụng Office.
