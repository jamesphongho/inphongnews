---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: BitLocker là gì, máy đòi khóa khôi phục thì làm sao?
duong_dan: bitlocker-la-gi
tu_khoa: BitLocker là gì
mo_ta: BitLocker là gì, vì sao máy bỗng đòi khóa khôi phục 48 số, tìm khóa ở đâu? Các chỗ cần tìm theo thứ tự, và điều phải biết trước khi cài lại máy.
sapo: BitLocker là gì? Là lớp khóa ổ đĩa của Windows. Máy đòi khóa khôi phục thì lấy điện thoại vào aka.ms/myrecoverykey, đăng nhập tài khoản Microsoft để xem dãy 48 số. Không có khóa thì không mở được dữ liệu.
ngay_dang: 2027-01-27
dang_luc: 2027-01-27T07:00+07:00
anh_alt: Ảnh bìa bài giải thích BitLocker là gì
---
## Máy đang đòi khóa: làm gì trước?

Đừng bấm đặt lại máy, đừng cài lại Windows. Dữ liệu vẫn còn nguyên, chỉ đang bị khóa. Làm theo thứ tự này:

1. Nhìn màn hình xanh, tìm dòng **Recovery key ID** (ID khóa khôi phục). Chụp lại, chú ý 8 ký tự đầu.
2. Lấy điện thoại hoặc máy khác, mở trình duyệt, vào `aka.ms/myrecoverykey`.
3. Đăng nhập tài khoản Microsoft đã dùng lúc cài máy. Windows 11 từ bản 24H2 có hiện gợi ý tài khoản nào đang giữ khóa.
4. Trong danh sách, tìm dòng có ID khớp với 8 ký tự vừa chụp.
5. Gõ dãy 48 số bên cạnh vào máy đang khóa, nhấn Enter.

Khớp ID mà gõ vẫn báo sai thì gõ lại chậm từng cụm 6 số. ID không khớp thì đó là khóa của ổ khác, tìm tiếp ở mục sau.

## Không thấy khóa trong tài khoản thì tìm ở đâu?

Khóa nằm ở đâu là do lúc bật BitLocker đã chọn lưu chỗ nào. Tìm lần lượt:

- **Tài khoản Microsoft khác.** Bạn có thể có hai, ba tài khoản: Hotmail cũ, Outlook, Gmail từng đăng ký với Microsoft. Thử hết.
- **Tài khoản của người cài máy giúp.** Con cháu, bạn bè, tiệm máy tính từng đăng nhập tài khoản của họ lúc cài thì khóa nằm bên đó. Gọi hỏi, đọc cho họ 8 ký tự đầu của ID.
- **Tài khoản cơ quan, trường học.** Vào `aka.ms/aadrecoverykey`, chọn **Devices**, chọn máy, rồi **View BitLocker Keys**. Không xem được thì nhờ bộ phận kỹ thuật.
- **Giấy in.** Lục chỗ cất hóa đơn, phiếu bảo hành của máy.
- **USB.** Cắm USB vào máy đang khóa rồi làm theo chữ trên màn hình. Khóa lưu thành tệp văn bản thì cắm USB sang máy khác để đọc.

## Không tìm ra khóa thì còn cách nào không?

Không có cách mở dữ liệu. Microsoft ghi rõ bộ phận hỗ trợ của họ cũng chịu, khóa đã mất thì hãng không cấp lại được.

Nếu máy đòi khóa ngay sau khi bạn vừa đổi thứ gì, như chỉnh BIOS, lắp thêm linh kiện hay đổi thứ tự khởi động, thử trả lại như cũ rồi bật máy. Có khi máy nhận ra và hết hỏi.

Hết đường rồi thì chỉ còn đặt lại máy, và việc này **xóa sạch mọi tệp trong máy**. Cân nhắc kỹ trước khi bấm, vì tuần sau tìm ra khóa cũng đã muộn. Chưa cần máy gấp thì cứ cất đó và tìm tiếp.

Trên mạng có chỗ nhận "mở BitLocker không cần khóa". Đừng chuyển tiền trước, đừng tải phần mềm họ gửi.

## BitLocker là gì mà khóa chặt vậy?

Hình dung ổ cứng là cái két sắt. Dữ liệu cất trong két được xáo trộn bằng mã, ai tháo ổ đem gắn sang máy khác cũng chỉ thấy một mớ vô nghĩa.

Hằng ngày bạn không thấy két, vì có người gác giữ chìa. Đó là **TPM**, con chip nhỏ trên bo mạch. Lúc bật máy, TPM xem mọi thứ có giống lần trước không. Giống thì mở két, bạn vào Windows như thường.

Thấy khác lạ, người gác không mở nữa và đòi chìa dự phòng. Chìa đó là khóa khôi phục 48 số.

Mật khẩu hay mã PIN đăng nhập Windows không thay được chìa dự phòng này. Hai thứ khác nhau.

## Tôi có bật đâu mà máy tự khóa?

Nhiều máy tự bật. Windows có tính năng **Mã hóa thiết bị** (Device encryption), dùng chính BitLocker. Khi cài máy mới và đăng nhập tài khoản Microsoft có quyền quản trị, Windows tự khóa ổ rồi gửi khóa khôi phục lên tài khoản đó. Từ Windows 11 24H2, điều kiện phần cứng nới ra nên càng nhiều máy thuộc diện này.

Những chuyện hay làm người gác nghi ngờ:

| Chuyện xảy ra | Vì sao máy đòi khóa |
|---|---|
| Cập nhật BIOS hoặc UEFI | Phần khởi động đã khác lần trước |
| Thay bo mạch chủ | TPM mới, không giữ chìa cũ |
| Tắt hoặc xóa TPM trong BIOS | Người gác vắng mặt |
| Tháo ổ gắn sang máy khác | Két bị đưa sang nhà lạ |
| Gắn hay tháo đế cắm laptop | Cấu hình lúc khởi động thay đổi |

Mở được rồi mà lần nào bật cũng hỏi lại thì có thứ vẫn đang khác. Nhớ xem vừa đổi gì trong BIOS, hoặc nhờ thợ kiểm tra TPM.

## Kiểm tra máy có đang khóa ổ không

Làm lúc máy còn chạy tốt.

1. Bấm **Start**, gõ `cmd`, bấm chuột phải vào **Command Prompt**, chọn **Run as administrator**.
2. Gõ lệnh này rồi nhấn Enter:

`manage-bde -status`

3. Xem dòng **Protection Status** của ổ C. Ghi **Protection On** là đang khóa.

Đang khóa thì vào `aka.ms/myrecoverykey` ngay xem có khóa của máy này chưa. Có rồi thì chép tay hoặc in ra, cất cùng giấy tờ nhà. Đừng lưu khóa trên chính chiếc máy đó.

Đang khóa mà tài khoản không có khóa thì sao lưu ngay, lúc này máy còn mở được:

1. Bấm **Start**, gõ `BitLocker`, mở **Manage BitLocker** (Quản lý BitLocker).
2. Cạnh ổ C, chọn **Back up your recovery key** (Sao lưu khóa khôi phục).
3. Chọn lưu vào tài khoản Microsoft, lưu ra USB hoặc in. Xong bấm **Finish**.

Không thấy mục đó thì nhờ người rành máy sao lưu giúp. Chưa có khóa trong tay thì đừng cập nhật BIOS, đừng đem máy đi thay linh kiện.

Microsoft khuyên để nguyên tính năng này. Laptop mất mà ổ đang khóa thì người nhặt không xem được ảnh, hồ sơ của bạn. Giữ kỹ khóa là đủ, không cần bỏ két.

## Liên quan gì tới bạn

Ở Việt Nam, rất nhiều máy do tiệm cài sẵn rồi giao. Nhận máy, hỏi một câu: "Anh đăng nhập tài khoản Microsoft nào lúc cài?". Nếu là tài khoản của tiệm, đổi sang tài khoản của bạn rồi kiểm tra khóa. Chưa thấy khóa bên tài khoản mới thì sao lưu lại như mục trên.

Đem máy đi sửa, nhất là thay bo mạch hoặc cập nhật BIOS, nói trước là ổ có BitLocker và cầm theo khóa. Thợ có thể tạm ngưng BitLocker trước khi làm để khỏi bị hỏi khóa.

Mua laptop cũ thì bật máy, tắt hẳn, bật lại ngay trước mặt người bán. Máy đòi khóa mà họ không có thì đừng nhận. Máy vào được bình thường vẫn nên gõ lệnh kiểm tra, đang khóa thì sao lưu khóa về tài khoản của bạn.

## Nguồn

- [Microsoft – Find your BitLocker recovery key](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key): các nơi lưu khóa, khóa 48 số, hãng không tạo lại được khóa, đặt lại máy thì mất tệp.
- [Microsoft Learn – BitLocker và Mã hóa thiết bị](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/): vai trò của TPM, khi nào Windows tự bật, thay đổi từ 24H2.
- [Microsoft Learn – BitLocker recovery overview](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview): những chuyện làm máy đòi khóa, tạm ngưng trước khi cập nhật.
- [Microsoft Learn – manage-bde status](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/manage-bde-status): lệnh xem ổ nào đang được khóa.
- [Microsoft – Back up your BitLocker recovery key](https://support.microsoft.com/en-us/windows/security/encryption/back-up-your-bitlocker-recovery-key): các bước sao lưu khóa.
