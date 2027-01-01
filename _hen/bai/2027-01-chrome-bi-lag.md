---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Chrome bị lag, ngốn RAM: cách tìm đúng thẻ gây chậm
duong_dan: chrome-bi-lag
tu_khoa: Chrome bị lag
mo_ta: Chrome bị lag, ngốn RAM thường do một vài thẻ hoặc tiện ích. Cách mở Trình quản lý tác vụ của Chrome, tìm đúng thủ phạm và chỉnh Trình tiết kiệm bộ nhớ.
sapo: Chrome bị lag thì nhấn Shift + Esc ngay trong Chrome để mở bảng tác vụ riêng của nó. Bấm cột bộ nhớ hoặc CPU, bạn thấy liền thẻ hay tiện ích nào nặng nhất để tắt đúng cái đó.
ngay_dang: 2027-01-25
dang_luc: 2027-01-25T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn tìm thẻ gây nặng khi Chrome bị lag
---
## Chrome bị lag vì thẻ nào? Nhấn Shift + Esc

Task Manager của Windows chỉ hiện một loạt dòng Google Chrome giống nhau. Chrome có bảng riêng, ghi rõ tên từng thẻ:

1. Đang ở cửa sổ Chrome, nhấn **Shift + Esc**. Hoặc bấm dấu ba chấm, chọn **Công cụ khác > Trình quản lý tác vụ** (More tools > Task manager).
2. Bấm đầu cột **Bộ nhớ** (Memory) để dòng nặng nhất lên đầu.
3. Bấm tiếp cột **CPU**, chờ vài giây xem dòng nào đứng yên ở trên.
4. Chọn dòng đó, bấm **Kết thúc quá trình** (End process).

Biểu mẫu đang điền dở hay bài chưa lưu trong thẻ bị kết thúc sẽ mất, nên lưu lại trước.

Đọc hai cột này khác nhau:

| Thấy gì | Nghĩa là | Làm gì |
|---|---|---|
| Một thẻ chiếm bộ nhớ gấp nhiều lần thẻ khác | Trang nặng hoặc mở quá lâu | Tải lại trang, không bớt thì đóng |
| Một thẻ CPU luôn cao dù bạn không đụng | Video, quảng cáo động, trang lỗi | Đóng thẻ |
| Dòng ghi **Tiện ích** (Extension) đứng đầu | Tiện ích ăn máy | Tắt tiện ích đó |
| Không dòng nào nổi bật, chỉ quá nhiều thẻ | Cộng dồn | Bật Trình tiết kiệm bộ nhớ |
| Bảng thấy nhẹ mà Chrome vẫn khựng | Nghẽn mạng hoặc máy | Xem mục cuối phần sửa |

Chrome chạy mỗi thẻ gần như một chương trình riêng. Nhờ vậy một trang hỏng không kéo sập cả trình duyệt, đổi lại tốn RAM hơn.

## Tiện ích: thứ bạn cài rồi quên

Tiện ích có thể chạy trên mọi trang bạn mở, nên một cái viết kém làm chậm tất cả. Thử nhanh bằng cửa sổ ẩn danh, **Ctrl + Shift + N**. Tiện ích không chạy ở đó, trừ cái nào bạn đã cho phép ở chế độ ẩn danh. Cùng trang ấy mà ẩn danh mượt hẳn thì nghi tiện ích.

Bấm dấu ba chấm, chọn **Tiện ích > Quản lý các tiện ích** (Extensions > Manage extensions). Gạt tắt hết, rồi bật lại từng cái, mỗi lần dùng thử vài phút. Cái nào bật lên là lag thì gỡ. Cái nào không nhớ cài để làm gì cũng nên gỡ.

## Bật Trình tiết kiệm bộ nhớ

Tính năng này cho những thẻ lâu không đụng tới nghỉ, bấm vào lại thì trang tự tải lại.

1. Bấm dấu ba chấm, vào **Cài đặt > Hiệu suất** (Settings > Performance).
2. Bật **Trình tiết kiệm bộ nhớ** (Memory Saver).
3. Chọn mức. Google khuyên dùng **Cân bằng**. Máy 4 hoặc 8 GB RAM có thể thử **Tối đa**, thẻ sẽ nghỉ sớm hơn.

Trang nào cần luôn thức, như trang quản lý đơn hàng, bạn thêm vào mục **Luôn duy trì các trang web này ở trạng thái hoạt động** ngay bên dưới. Thẻ đang phát nhạc, đang gọi video, đang tải tệp hay đã ghim thì Chrome có thể để yên.

Muốn soi từng thẻ mà không mở bảng tác vụ, vào **Cài đặt > Giao diện** (Appearance), bật mục hiện bộ nhớ của thẻ khi di chuột. Rê chuột lên thẻ là thấy số MB.

## Chuyển sang cửa sổ khác thì thẻ cũ đứng hình

Kiểu lag này thường do Chrome cố ý tiết kiệm:

- Laptop đang chạy pin, **Trình tiết kiệm pin** (Energy Saver) giảm việc của các thẻ chạy nền. Cắm sạc xem có hết không.
- Trình tiết kiệm bộ nhớ vừa cho thẻ nghỉ. Thêm trang đó vào danh sách luôn hoạt động.

Cả hai đều nằm trong **Cài đặt > Hiệu suất**. Tắt thử từng cái một để biết cái nào gây ra.

## Cập nhật, rồi thử tăng tốc đồ họa

Mở **Trợ giúp > Giới thiệu về Google Chrome** từ dấu ba chấm. Chrome tự tìm bản mới, có nút **Chạy lại** (Relaunch) thì bấm.

Video giật, cuộn trang rách hình, trong khi bảng tác vụ không có gì nặng, thì vào **Cài đặt > Hệ thống** (System), gạt công tắc tăng tốc đồ họa (**Use graphics acceleration when available**) sang trạng thái ngược lại và chạy lại Chrome. Tính năng này đẩy việc vẽ hình sang chip đồ họa. Nó đang tắt thì CPU phải gánh, nên bật lên. Nó đang bật mà hình vẫn lỗi thì có thể do driver, tắt thử để biết. Không khác gì thì trả về như trước.

## Vẫn lag thì khoanh vùng tiếp

- **Mở cùng trang đó bằng Edge.** Edge cũng chậm thì lỗi ở trang, ở mạng hoặc ở máy.
- **Nhìn RAM trong Task Manager của Windows.** Đã sát trần khi chỉ mở vài thẻ thì máy thiếu RAM, chỉnh Chrome chỉ đỡ phần nào.
- **Trang chủ, công cụ tìm kiếm tự đổi, quảng cáo bật lung tung.** Quét bằng Bảo mật Windows, rồi vào **Cài đặt > Đặt lại chế độ cài đặt** (Reset settings) để đưa Chrome về mặc định.

Đặt lại sẽ tắt tiện ích, bỏ thẻ đã ghim và xóa cookie, bạn phải đăng nhập lại nhiều trang. Máy khác đăng nhập cùng tài khoản Chrome cũng bị đổi theo. Dấu trang và mật khẩu đã lưu vẫn còn.

"Phần mềm tăng tốc Chrome" tải từ trang lạ thì bỏ qua, mọi thứ cần chỉnh đều có sẵn trong trình duyệt.

## Liên quan gì tới bạn

Bán hàng trên nhiều sàn thường mở sẵn trang quản lý Shopee, TikTok Shop, hộp chat và vài bảng tính suốt ngày. Cho các trang chat vào danh sách luôn hoạt động để khỏi lỡ tin của khách, còn lại để Chrome tự cho nghỉ. Gom việc mỗi sàn vào một **nhóm thẻ** (Tab group) rồi thu gọn cho đỡ rối.

Cuối ngày đóng hẳn Chrome thay vì để máy ngủ với vài chục thẻ. Sợ mất thẻ thì vào **Cài đặt > Khi khởi động**, chọn tiếp tục từ nơi bạn đã dừng, sáng mai mở lên còn nguyên.

## Nguồn

- [Google – Tăng tốc Google Chrome](https://support.google.com/chrome/answer/1385029?hl=vi&co=GENIE.Platform%3DDesktop): Trình quản lý tác vụ, tắt tiện ích, đóng thẻ.
- [Google – Tùy chỉnh hiệu suất của Chrome](https://support.google.com/chrome/answer/12929150?hl=vi): Trình tiết kiệm bộ nhớ, tiết kiệm pin, danh sách luôn hoạt động, mức bộ nhớ từng thẻ.
- [Google – Phím tắt cho Chrome](https://support.google.com/chrome/answer/157179?hl=vi&co=GENIE.Platform%3DDesktop): Shift + Esc mở Trình quản lý tác vụ.
- [Google – Thay đổi hình nền và hiệu ứng trong Google Meet](https://support.google.com/meet/answer/10058482?hl=vi&co=GENIE.Platform%3DDesktop): chỗ bật tăng tốc đồ họa trong Chrome.
- [Google – Cài đặt và quản lý tiện ích](https://support.google.com/chrome_webstore/answer/2664769?hl=vi): quyền chạy ở chế độ ẩn danh.
- [Google – Quản lý thẻ trong Chrome](https://support.google.com/chrome/answer/2391819?hl=vi&co=GENIE.Platform%3DDesktop): tạo, thu gọn nhóm thẻ.
- [Google – Đặt lại các chế độ cài đặt Chrome về mặc định](https://support.google.com/chrome/answer/3296214?hl=vi): những gì thay đổi và những gì được giữ.
