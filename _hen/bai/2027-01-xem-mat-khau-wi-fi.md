---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách xem mật khẩu Wi-Fi trên máy tính đã từng kết nối
duong_dan: xem-mat-khau-wi-fi
tu_khoa: xem mật khẩu Wi-Fi trên máy tính
mo_ta: Cách xem mật khẩu Wi-Fi trên máy tính Windows 10, 11 đã từng kết nối, gồm cả mạng cũ không còn bắt sóng, kèm lệnh netsh và cách xử lý khi không hiện.
sapo: Muốn xem mật khẩu Wi-Fi trên máy tính Windows 11, vào Cài đặt > Mạng & Internet > Wi-Fi, mở thuộc tính của mạng rồi bấm Hiển thị. Cách này chỉ lấy lại mật khẩu máy bạn đã lưu.
ngay_dang: 2027-01-23
dang_luc: 2027-01-23T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn xem mật khẩu Wi-Fi trên máy tính
---
## Xem mật khẩu Wi-Fi trên máy tính Windows 11

Mạng bạn đang nối:

1. Bấm **Start**, mở **Cài đặt** (Settings).
2. Chọn **Mạng & Internet** (Network & internet), rồi **Wi-Fi**.
3. Bấm vào dòng có tên mạng kèm chữ **thuộc tính** (properties).
4. Tìm dòng **Mật khẩu mạng Wi-Fi** (Wi-Fi network password), bấm **Hiển thị** (Show).

Ở trang này còn có mã QR. Điện thoại quét mã là vào mạng, khỏi đọc mật khẩu.

Mạng từng dùng mà giờ không nối, ví dụ Wi-Fi nhà cũ:

1. Cũng ở trang **Wi-Fi**, chọn **Quản lý các mạng đã biết** (Manage known networks).
2. Bấm vào tên mạng, rồi bấm **Hiển thị** ở dòng mật khẩu.

## Windows 10 xem ở đâu?

Windows 10 đi vòng qua cửa sổ kiểu cũ. Máy phải đang nối vào mạng cần xem:

1. Vào **Cài đặt > Mạng & Internet > Trạng thái** (Status), chọn **Trung tâm Mạng và Chia sẻ** (Network and Sharing Center).
2. Cạnh chữ **Kết nối** (Connections), bấm vào tên mạng Wi-Fi.
3. Bấm **Thuộc tính Không dây** (Wireless Properties), mở thẻ **Bảo mật** (Security).
4. Đánh dấu ô **Hiển thị ký tự** (Show characters). Mật khẩu hiện ở ô phía trên.

Đường này cũng có trên nhiều máy Windows 11: nhấn **Windows + R**, gõ `ncpa.cpl`, bấm đúp vào biểu tượng Wi-Fi rồi làm tiếp từ bước 3.

## Xem mạng cũ bằng lệnh, khi bảng cài đặt không có

Cách này hợp với Windows 10 khi muốn xem mạng không còn bắt sóng. Mật khẩu sẽ hiện nguyên chữ trên màn hình, nên xem quanh mình có ai không đã.

1. Bấm **Start**, gõ `cmd`, bấm chuột phải vào **Dấu nhắc Lệnh** (Command Prompt), chọn **Chạy với tư cách người quản trị** (Run as administrator).
2. Gõ lệnh sau để xem danh sách mạng máy đã lưu:

`netsh wlan show profiles`

3. Chép đúng tên mạng cần xem vào giữa hai dấu ngoặc kép của lệnh này:

`netsh wlan show profiles name="Ten mang" key=clear`

4. Tìm phần **Security settings**, đọc dòng **Key Content**. Đó là mật khẩu. Windows tiếng Việt có thể ghi tên dòng này khác đi.
5. Đóng cửa sổ lệnh ngay khi ghi xong.

Lệnh chỉ hiện mật khẩu dạng chữ khi tài khoản của bạn có quyền quản trị trên máy. Tên mạng có dấu tiếng Việt mà lệnh không nhận thì quay lại cách bấm trong Cài đặt.

## Vì sao máy giữ được mật khẩu?

Nối thành công một lần là Windows lưu tên mạng cùng mật khẩu để lần sau vào nhanh. Vì vậy máy chỉ cho xem mật khẩu của mạng nó từng vào. Mạng của hàng xóm chưa từng nối thì không có gì để xem. Phần mềm nào hứa dò được mật khẩu Wi-Fi lạ thì đừng cài, vừa là dùng trộm mạng, vừa dễ rước mã độc.

Hệ quả thứ hai: ai mở được máy bạn bằng tài khoản quản trị cũng xem được mật khẩu Wi-Fi nhà bạn. Rời bàn thì nhấn **Windows + L** để khóa màn hình.

## Không xem được hoặc gõ vào vẫn sai

| Bạn gặp | Vì sao | Làm gì |
|---|---|---|
| Không có nút Hiển thị, hoặc máy đòi mật khẩu quản trị | Tài khoản bạn dùng bị giới hạn | Nhờ người giữ tài khoản quản trị |
| Dòng Key Content không có | Chạy lệnh chưa đúng quyền, hoặc mạng không có mật khẩu | Mở lại Command Prompt với quyền quản trị |
| Mật khẩu hiện ra nhưng điện thoại báo sai | Gõ nhầm chữ dễ lẫn, hoặc mạng đã đổi mật khẩu | Để ý chữ hoa, chữ thường, số 0 với chữ O, số 1 với chữ l |
| Wi-Fi công ty đòi cả tên đăng nhập | Mạng dùng tài khoản riêng từng người | Hỏi bộ phận kỹ thuật |
| Tên mạng không có trong danh sách | Máy đã quên mạng, hoặc đã cài lại Windows | Xem nhãn dưới bộ phát Wi-Fi |

Nhãn dán dưới bộ phát thường ghi tên mạng và mật khẩu lúc xuất xưởng. Nó chỉ dùng được khi chưa ai đổi. Đã đổi mà không ai nhớ thì vào trang quản trị của bộ phát để đặt mật khẩu mới, hoặc nhờ kỹ thuật nhà mạng. Bấm nút Reset sẽ xóa luôn cấu hình đường truyền, nên gọi hỏi họ trước khi bấm.

## Liên quan gì tới bạn

Nhà mới mua tivi, camera hay máy in thì cần đúng mật khẩu này. Xem một lần rồi ghi vào sổ tay trong nhà, hoặc vào phần mềm quản lý mật khẩu, lần sau khỏi mò.

Nếu mật khẩu đã đưa cho quá nhiều người, như ở nhà trọ hoặc tiệm nhỏ, xem lại không giải quyết được gì. Hãy đổi mật khẩu mới và bật Wi-Fi khách cho người lạ dùng riêng.

Sắp bán hoặc cho laptop thì nhớ xóa các mạng đã lưu: vào **Quản lý các mạng đã biết**, bấm **Quên** (Forget) ở từng mạng. Người mua sau sẽ không xem được Wi-Fi nhà bạn, nhà ba mẹ hay cơ quan.

## Nguồn

- [Microsoft – Kết nối với mạng Wi-Fi trong Windows](https://support.microsoft.com/vi-vn/windows/experience/connectivity-networking/connect-to-a-wi-fi-network-in-windows): chỗ xem mật khẩu trên Windows 11 và Windows 10, mã QR ở trang thuộc tính.
- [Microsoft Learn – netsh wlan](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-wlan): nhóm lệnh `netsh wlan` và ý nghĩa của `key=clear`.
- [Microsoft Q&A – How to locate Wi-Fi password](https://learn.microsoft.com/en-us/answers/questions/5993432/how-to-locate-wi-fi-password): câu trả lời của người dùng trên diễn đàn Microsoft về dòng Key Content.
