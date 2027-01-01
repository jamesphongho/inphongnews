---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: BIOS là gì, vào thế nào và có nên cập nhật không?
duong_dan: bios-la-gi
tu_khoa: BIOS là gì
mo_ta: BIOS là gì, cách vào BIOS trên Windows 10 và 11, khi nào nên cập nhật và phải chuẩn bị gì với BitLocker, sạc pin, bản sao lưu để máy không bị hỏng.
sapo: BIOS là gì? Là phần mềm nằm sẵn trên bo mạch, chạy trước Windows để đánh thức phần cứng. Máy đang ổn thì chưa cần vội cập nhật. Có cập nhật thì chỉ lấy bản của hãng, đúng mã máy.
ngay_dang: 2027-01-12
dang_luc: 2027-01-12T07:00+07:00
anh_alt: Ảnh bìa bài giải thích BIOS là gì và cách vào BIOS
---
## BIOS là gì?

Mỗi sáng có một người tới tiệm sớm nhất. Họ bật cầu dao, kéo cửa, xem đèn quạt có chạy không, rồi giao chìa khóa cho quản lý và lui ra sau. Khách vào chỉ thấy quản lý.

Trong máy tính, người mở cửa đó là BIOS, còn quản lý là Windows. Bạn nhấn nút nguồn, BIOS gọi dậy bàn phím, màn hình, RAM, ổ cứng, kiểm tra nhanh một lượt rồi chuyển quyền cho Windows. BIOS nằm trên chip ở bo mạch chủ, nên thay ổ cứng hay cài lại Windows thì nó vẫn còn đó.

Máy đời mới dùng bản kế nhiệm tên là **UEFI**, có thêm tính năng bảo mật. Người ta vẫn quen gọi chung là BIOS, và nhiều hãng cũng ghi vậy trên trang tải về.

## Vào BIOS bằng cách nào?

**Cách 1, từ trong Windows.** Dùng được khi máy còn vào Windows bình thường. Lưu hết việc đang làm trước.

1. Bấm **Start**, bấm biểu tượng **Nguồn** (Power).
2. Giữ phím **Shift** và bấm **Khởi động lại** (Restart).
3. Ở màn hình xanh, chọn **Khắc phục sự cố** (Troubleshoot) > **Tùy chọn nâng cao** (Advanced options) > **Cài đặt chương trình cơ sở UEFI** (UEFI Firmware Settings).
4. Bấm **Khởi động lại**. Máy tự vào màn hình BIOS.

Không thấy mục UEFI thì máy có thể đang chạy kiểu BIOS cũ, hãy dùng cách 2.

**Cách 2, bằng phím lúc bật máy.** Tắt hẳn máy, nhấn nút nguồn rồi gõ liên tục phím của hãng. Microsoft liệt kê các phím hay gặp là Esc, Delete, F1, F2, F10, F11, F12. Laptop ASUS thì giữ F2 rồi nhấn nút nguồn. Nhiều máy có ghi phím ở góc màn hình lúc vừa bật. Bấm hụt, Windows lên mất thì chọn **Khởi động lại** rồi gõ phím sớm hơn.

Vào xem rồi muốn ra, chọn mục thoát không lưu, thường ghi là **Exit Without Saving** hoặc **Discard Changes**.

## Trong đó chỉnh gì, đừng đụng gì?

| Mục | Người dùng thường | Ghi chú |
|---|---|---|
| Boot order, thứ tự khởi động | Có lúc cần | Để cài Windows từ USB, cài xong trả về như cũ. Máy có BitLocker thì cầm sẵn khóa |
| Ngày giờ | Xem được | Sai giờ mỗi lần bật máy có thể là pin trên bo mạch đã yếu |
| Giới hạn sạc pin | Chỉnh được | Một số laptop có mục này, hợp với máy cắm sạc cả ngày |
| Secure Boot, TPM | Để yên | Tắt đi thì máy có thể đòi khóa BitLocker |
| Điện áp, xung nhịp | Để yên | Chỉnh sai thì máy treo hoặc nóng |

Lỡ tay đổi lung tung mà chưa lưu thì thoát không lưu. Đã lưu rồi thì tìm mục trả về mặc định, thường tên là **Load Defaults**. Mục này xóa luôn những chỗ tiệm hay người khác từng chỉnh có chủ ý, nên chụp lại các màn hình trước khi bấm và cầm sẵn khóa BitLocker.

## Có nên cập nhật BIOS không?

Có, khi bản mới giải quyết đúng thứ bạn cần. ASUS nêu các lý do như sửa lỗi đã biết, tăng ổn định, nhận phần cứng mới. Bản vá lỗ hổng bảo mật cũng là lý do chính đáng.

- **Nên:** hãng báo bản vá bảo mật cho đúng máy bạn, máy gặp lỗi có ghi trong phần mô tả bản mới, hoặc bạn sắp thay CPU mà bo mạch cần bản mới để nhận.
- **Chưa cần:** máy chạy ổn, bản mới không ghi điều gì liên quan, bạn chỉ mong máy nhanh hơn. Cập nhật BIOS hiếm khi làm máy nhanh lên thấy rõ.
- **Khoan đã:** pin chai tắt phụt, hôm đó hay cúp điện, hoặc sáng mai cần máy để đi thi.

Lý do phải cẩn thận nằm ở vai trò của nó. Đang ghi dở mà mất điện, máy có thể không còn người mở cửa. Khi ấy đèn nguồn sáng mà màn hình đen. Có dòng máy tự cứu được theo hướng dẫn của hãng, không thì phải đem tới trung tâm bảo hành. ASUS còn không cho hạ về bản cũ.

## Trước khi cập nhật phải chuẩn bị gì?

Làm đủ năm việc này rồi mới bấm:

1. **Chép dữ liệu quan trọng** ra ổ rời hoặc đám mây.
2. **Lấy sẵn khóa BitLocker 48 số.** Dùng điện thoại vào `aka.ms/myrecoverykey`, đăng nhập tài khoản Microsoft, chép khóa ra giấy hoặc chụp bằng điện thoại. Cập nhật BIOS là một trong những việc có thể khiến Windows đòi khóa này. Không thấy khóa thì trên Windows 11 xem **Cài đặt > Quyền riêng tư & bảo mật > Mã hóa thiết bị** (Device encryption), rồi gõ `BitLocker` vào ô tìm kiếm xem ổ C có đang bật không. Cả hai đều tắt thì máy chưa khóa ổ, làm tiếp được. Đang bật mà không có khóa thì dừng, vì Microsoft không cấp lại được, mất khóa là phải xóa sạch máy.
3. **Tạm dừng BitLocker nếu máy có mục đó.** Gõ `BitLocker` vào ô tìm kiếm, mở **Quản lý BitLocker** (Manage BitLocker), chọn **Tạm dừng bảo vệ** (Suspend protection) ở ổ C. Dữ liệu vẫn được mã hóa. Cập nhật xong, vào lại xem bảo vệ đã bật chưa. Máy bản Home thường không có mục này, nên nếu Mã hóa thiết bị đang bật thì khóa ở bước 2 là bắt buộc.
4. **Ghi đúng mã máy và bản BIOS đang dùng.** Gõ `msinfo32` vào ô tìm kiếm, xem dòng **System Model** và **BIOS Version/Date**.
5. **Cắm sạc.** ASUS đòi pin từ 20% trở lên và phải cắm điện suốt lúc cập nhật.

## Cập nhật ở đâu cho an toàn?

Xem **Windows Update** trước, có máy nhận bản BIOS qua đó. Kế tiếp là ứng dụng cài sẵn của hãng như MyASUS, hoặc trang hỗ trợ của đúng hãng, tìm theo đúng mã máy.

Không lấy tệp từ diễn đàn, nhóm chat hay trang "tổng hợp driver". Cũng đừng dùng bản của máy tên gần giống. Mã máy lệch một chữ cái ở cuối cũng có thể là bo mạch khác.

Trong lúc chạy, màn hình có thể đen vài phút, máy có thể tự khởi động lại. Cứ để yên, đừng giữ nút nguồn. Khi thấy lại màn hình đăng nhập Windows, mở `msinfo32` xem số bản đã đổi là xong. Chờ rất lâu không động tĩnh thì gọi tổng đài của hãng trước khi tự tắt máy.

## Liên quan gì tới bạn

Tiệm sửa máy ở mình hay gợi ý "nâng BIOS cho mượt". Bạn hỏi lại: bản mới sửa lỗi gì, tệp lấy từ trang nào, hỏng thì tiệm chịu hay mình chịu. Không trả lời được câu đầu thì chưa cần làm.

Máy còn bảo hành thì nhờ trung tâm của hãng. Máy bạn đang dùng ngon, hôm nay chỉ cần làm một việc là lấy khóa BitLocker cất sẵn. Lúc máy bất ngờ đòi, bạn sẽ mừng vì đã có.

## Nguồn

- [ASUS – Cách cập nhật BIOS bằng ASUS Firmware Update/EZ Flash](https://www.asus.com/vn/support/faq/1008859/): BIOS làm gì, lý do cập nhật, lưu ý sao lưu, sạc pin, khóa BitLocker.
- [ASUS – Cách vào màn hình cấu hình BIOS](https://www.asus.com/vn/support/faq/1008829/): đường vào từ Windows và phím F2.
- [ASUS – Cập nhật BIOS bị gián đoạn, laptop màn hình đen](https://www.asus.com/vn/support/faq/1040405/): hậu quả khi cập nhật dở dang và cách cứu.
- [ASUS – Cách kiểm tra tên model và phiên bản BIOS](https://www.asus.com/vn/support/faq/1030673/): tìm đúng mã máy trước khi tải.
- [Microsoft Learn – Boot to UEFI Mode or legacy BIOS mode](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/boot-to-uefi-mode-or-legacy-bios-mode): các phím hay gặp, cách giữ Shift khi khởi động lại.
- [Microsoft Learn – BitLocker recovery overview](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview): nâng cấp BIOS có thể làm máy đòi khóa, tạm dừng bảo vệ để tránh.
- [Microsoft Learn – BitLocker preboot recovery screen](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/preboot-recovery-screen): tắt Secure Boot có thể làm máy đòi khóa.
- [Microsoft – Mã hóa thiết bị trong Windows](https://support.microsoft.com/vi-vn/windows/security/encryption/device-encryption-in-windows): chỗ xem máy có đang mã hóa không, khác biệt giữa bản Home và Pro.
- [Microsoft – Tìm khóa khôi phục BitLocker của bạn](https://support.microsoft.com/vi-vn/windows/security/encryption/find-your-bitlocker-recovery-key): khóa 48 số, nơi tra, mất khóa thì sao.
