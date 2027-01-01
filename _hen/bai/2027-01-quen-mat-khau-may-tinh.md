---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Quên mật khẩu máy tính: cách đặt lại đúng loại tài khoản
duong_dan: quen-mat-khau-may-tinh
tu_khoa: quên mật khẩu máy tính
mo_ta: Quên mật khẩu máy tính Windows: cách nhận ra tài khoản Microsoft hay tài khoản cục bộ, cách đặt lại chính thức và điều phải biết trước khi xóa máy.
sapo: Quên mật khẩu máy tính thì xem màn hình đăng nhập có hiện email không. Có email là tài khoản Microsoft, đặt lại được bằng điện thoại. Không có email là tài khoản cục bộ, cần câu hỏi bảo mật đã đặt trước.
ngay_dang: 2027-01-17
dang_luc: 2027-01-17T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn xử lý khi quên mật khẩu máy tính
---
## Thử ba thứ này trước khi đặt lại

Nhiều lần mật khẩu vẫn đúng, chỉ là gõ sai:

- **Caps Lock** đang bật, hoặc **Num Lock** tắt nên phím số không ăn.
- Bộ gõ tiếng Việt biến chữ. Mật khẩu có `aa`, `dd`, `w` dễ thành â, đ, ư. Bấm biểu tượng con mắt ở ô mật khẩu để xem chữ thật.
- Nhập nhầm loại. **Mã PIN** là mã riêng của từng máy, khác mật khẩu tài khoản Microsoft. Bấm **Tùy chọn đăng nhập** (Sign-in options) để đổi qua lại giữa PIN, mật khẩu và vân tay.

Vẫn không vào được thì xem mình thuộc loại nào.

## Quên mật khẩu máy tính: nhận ra loại tài khoản

Nhìn màn hình đăng nhập:

| Dấu hiệu | Loại tài khoản | Cách đặt lại |
|---|---|---|
| Có địa chỉ email dưới tên | Tài khoản Microsoft | Qua mạng, bằng điện thoại |
| Chỉ có tên, không có email | Tài khoản cục bộ (Local account) | Câu hỏi bảo mật, hoặc nhờ quản trị viên |
| Ô PIN có dòng **Tôi quên mã PIN** (I forgot my PIN) | Tài khoản Microsoft | Bấm vào dòng đó |
| Tên công ty, trường học | Tài khoản cơ quan | Gọi phòng IT |

Dòng "Tôi quên mã PIN" ở màn hình đăng nhập chỉ dành cho tài khoản Microsoft, nên đây là dấu hiệu khá chắc khi email bị ẩn.

## Tài khoản Microsoft: đặt lại bằng điện thoại

1. Trên điện thoại, mở trình duyệt và tự gõ địa chỉ `account.live.com/password/reset`. Đừng bấm vào quảng cáo "lấy lại mật khẩu".
2. Nhập email hiện trên màn hình đăng nhập của máy.
3. Chọn cách nhận mã xác minh qua email phụ hoặc số điện thoại đã khai.
4. Nhập mã, đặt mật khẩu mới.
5. Nối mạng cho máy tính từ biểu tượng mạng ở góc phải dưới, rồi đăng nhập bằng mật khẩu mới.

Máy phải có mạng ở bước cuối thì mới biết mật khẩu đã đổi. Máy báo sai trong khi điện thoại đăng nhập được thì kiểm tra Wi-Fi trước.

Bạn cũng có thể bấm **Tôi quên mật khẩu** (I forgot my password) ngay trên màn hình đăng nhập của máy.

Mất luôn số điện thoại và email phụ thì điền theo các bước xác minh của trang đặt lại. Microsoft nói rõ nhân viên hỗ trợ không được gửi liên kết đặt lại hay sửa tài khoản giúp bạn. Ai nhắn tin tự xưng Microsoft và xin mã xác minh đều là lừa đảo.

## Tài khoản cục bộ: câu hỏi bảo mật

1. Nhập đại một mật khẩu rồi Enter, bấm **OK** khi máy báo sai.
2. Bấm **Đặt lại mật khẩu** (Reset password) vừa hiện ra.
3. Trả lời các câu hỏi bảo mật bạn đã đặt lúc tạo tài khoản.
4. Nhập mật khẩu mới và đăng nhập.

Từng tạo **đĩa đặt lại mật khẩu** (password reset disk) bằng USB thì cắm vào và chọn dùng đĩa đó ở cùng chỗ này.

**Không nhớ câu trả lời, nhưng trên máy có tài khoản quản trị khác:** nhờ người đó đăng nhập, mở **Quản lý Máy tính** (Computer Management), vào **Người dùng và nhóm cục bộ > Người dùng** (Local Users and Groups > Users). Bấm chuột phải vào tên bạn và chọn **Đặt mật khẩu** (Set Password). Bản Windows Home thường không có mục này.

Trước khi đặt hộ, nên biết một rủi ro: Windows khóa mật khẩu đã lưu và tệp mã hóa riêng (EFS) bằng khóa sinh ra từ mật khẩu cũ. Người khác đặt lại thay bạn thì phần dữ liệu đó có thể không mở được nữa. Ảnh, tài liệu thường không bị ảnh hưởng. Trả lời được câu hỏi bảo mật thì đi lối đó trước.

## Hết cách thì mới đặt lại máy

Microsoft cho biết không có tài khoản quản trị nào để đổi mật khẩu thì bạn phải đặt lại thiết bị. **Việc này gỡ ứng dụng, cài đặt và có thể xóa sạch tài liệu của bạn.** Đọc hết ba điều dưới trước khi bấm:

- **Dữ liệu:** kiểm tra OneDrive, Google Drive, Zalo trên điện thoại xem còn giữ bản nào. Tệp quan trọng chỉ nằm trên máy này thì dừng, hỏi nơi sửa uy tín trước.
- **Khóa BitLocker:** ổ đĩa có mã hóa có thể đòi khóa khôi phục 48 chữ số. Dùng thiết bị khác vào `aka.ms/myrecoverykey` để tìm. Chưa thấy khóa thì khoan bấm, vì Microsoft không tạo lại được khóa đã mất.
- **Điện:** cắm sạc suốt quá trình. Màn hình có thể đen tới 15 phút hoặc lâu hơn, đừng tự tắt máy.

Các bước:

1. Ở màn hình đăng nhập, bấm biểu tượng nguồn.
2. Giữ phím **Shift** rồi bấm **Khởi động lại** (Restart).
3. Chọn **Khắc phục sự cố > Đặt lại PC này** (Troubleshoot > Reset this PC).
4. Chọn **Giữ tệp của tôi** (Keep my files) hoặc **Xóa mọi thứ** (Remove everything), rồi làm theo màn hình.

Đi theo lối này mà chọn giữ tệp, máy sẽ bắt chọn tài khoản và nhập mật khẩu của tài khoản đó, theo hướng dẫn của ASUS. Đã quên thì thường chỉ còn lối xóa hết, nên câu hỏi về bản sao lưu ở trên mới quan trọng.

## Vào lại được rồi, làm ngay để khỏi lặp lại

Mở **Cài đặt > Tài khoản > Tùy chọn đăng nhập** (Settings > Accounts > Sign-in options), thêm PIN hoặc vân tay. Dùng tài khoản Microsoft thì cập nhật số điện thoại, email phụ. Dùng tài khoản cục bộ thì đặt lại câu hỏi bảo mật bằng đáp án bạn chắc chắn nhớ.

## Liên quan gì tới bạn

Laptop mua cũ hay được tiệm cài sẵn có khi đang gắn với email của người khác. Lúc đó bạn không có quyền đặt lại mật khẩu ấy, hãy liên hệ người bán để họ tự gỡ tài khoản trước mặt bạn.

Máy của ba mẹ thì ngồi lại mười phút: ghi email đăng nhập và số điện thoại nhận mã vào sổ giấy cất ở nhà. Nhiều người đổi SIM mà quên đổi số trong tài khoản, tới lúc cần mã thì tin nhắn bay về số cũ.

Đem máy tới tiệm thì mang theo giấy mua máy, và hỏi trước một câu: "cách này có mất dữ liệu trong ổ C không?".

## Nguồn

- [Microsoft – Đặt lại mật khẩu tài khoản Microsoft trong Windows](https://support.microsoft.com/vi-vn/accounts-billing/security/change-or-reset-your-microsoft-account-password-in-windows): đặt lại từ màn hình đăng nhập hoặc trình duyệt.
- [Microsoft – Đặt lại mật khẩu tài khoản cục bộ trong Windows](https://support.microsoft.com/vi-vn/windows/security/change-or-reset-your-local-account-password-in-windows): câu hỏi bảo mật, đĩa đặt lại, tài khoản quản trị khác.
- [Microsoft – Thay đổi hoặc đặt lại mã PIN trong Windows](https://support.microsoft.com/vi-vn/windows/security/change-or-reset-your-pin-in-windows): PIN khác mật khẩu, dòng quên mã PIN.
- [Microsoft – Đặt lại PC của bạn](https://support.microsoft.com/vi-vn/windows/experience/backup-recovery/reset-your-pc): giữ tệp hay xóa hết, lưu ý màn hình đen.
- [ASUS – Cách Reset hệ điều hành](https://www.asus.com/vn/support/faq/1013063/): chọn giữ tệp trong môi trường phục hồi phải nhập mật khẩu tài khoản.
- [Microsoft Learn – DPAPI backup keys](https://learn.microsoft.com/en-us/windows/win32/seccng/cng-dpapi-backup-keys-on-ad-domain-controllers): vì sao dữ liệu mã hóa không mở được khi người khác đặt lại mật khẩu.
- [Microsoft – Tìm khóa khôi phục BitLocker](https://support.microsoft.com/vi-vn/windows/security/encryption/find-your-bitlocker-recovery-key): nơi tìm khóa 48 chữ số.
