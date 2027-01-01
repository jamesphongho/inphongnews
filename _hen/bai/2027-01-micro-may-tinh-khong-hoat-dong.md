---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Micro máy tính không hoạt động khi họp: cách kiểm tra
duong_dan: micro-may-tinh-khong-hoat-dong
tu_khoa: micro máy tính không hoạt động
mo_ta: Micro máy tính không hoạt động khi họp thì thu thử trong Windows trước để biết lỗi ở máy hay ở Zoom, Meet, Zalo, rồi sửa đúng chỗ theo bảng trong bài.
sapo: Micro máy tính không hoạt động khi họp thì thu thử một câu trong Cài đặt âm thanh của Windows. Nghe lại có tiếng là lỗi ở ứng dụng họp, không có tiếng thì sửa quyền, thiết bị hoặc driver.
ngay_dang: 2027-01-11
dang_luc: 2027-01-11T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn kiểm tra khi micro máy tính không hoạt động
---
## Đang họp mà không ai nghe thấy: cứu gấp trong 1 phút

Làm nhanh ba việc này, chưa cần hiểu vì sao:

1. Nhìn nút micro trong cửa sổ họp, có gạch chéo thì bấm mở.
2. Xem trên dây hoặc vành tai nghe có nút tắt tiếng không, gạt thử một lần.
3. Bấm mũi tên cạnh nút micro trong ứng dụng họp, đổi sang micro khác trong danh sách rồi nói thử.

Chưa được thì vào họp bằng điện thoại để khỏi lỡ việc. Sửa máy tính sau.

## Thu thử trong Windows để biết lỗi nằm ở đâu

Đây là bước quyết định, đừng bỏ qua.

1. Trên Windows 11, mở **Cài đặt > Hệ thống > Âm thanh** (Settings > System > Sound).
2. Ở phần **Đầu vào** (Input), bấm vào đúng micro bạn đang dùng.
3. Bấm **Bắt đầu kiểm tra** (Start test), nói một câu bình thường, rồi bấm **Dừng kiểm tra** (Stop test).
4. Bấm **Phát** (Play) để nghe lại.

| Nghe lại thấy | Lỗi ở đâu | Làm gì |
|---|---|---|
| Rõ tiếng bạn | Ứng dụng họp | Sang mục Meet, Zoom, Zalo |
| Có tiếng nhưng nhỏ xíu | Âm lượng đầu vào | Kéo thanh **Âm lượng đầu vào** (Input volume) lên |
| Im lặng | Quyền, chọn nhầm micro, nút tắt tiếng | Sang mục kế tiếp |
| Không có micro nào trong danh sách | Kết nối hoặc driver | Sang mục driver |

Windows 10 cũng có phần Đầu vào trong **Cài đặt > Hệ thống > Âm thanh**, nói vào micro và nhìn thanh mức âm có nhảy không.

## Micro máy tính không hoạt động vì quyền hoặc chọn nhầm

Trên Windows 11, vào **Cài đặt > Quyền riêng tư & bảo mật > Micrô** (Settings > Privacy & security > Microphone), bật cả ba:

- **Truy nhập micrô** (Microphone access).
- **Cho phép các ứng dụng truy nhập micrô** (Let apps access your microphone).
- **Cho phép các ứng dụng trên máy tính truy nhập micrô** (Let desktop apps access your microphone).

Ứng dụng tải từ trang web của hãng thường không hiện tên trong danh sách. Chúng đi chung một công tắc thứ ba, nên tắt nó là nhiều ứng dụng cùng câm. Windows 10 để phần này ở **Cài đặt > Quyền riêng tư > Micrô**.

Quay lại phần Âm thanh, xem micro đang chọn là cái nào. Một laptop cắm tai nghe và webcam có thể có ba micro. Hay gặp nhất là bạn nói vào tai nghe trong lúc máy đang thu bằng webcam ở xa.

## Windows thu được, nhưng Meet, Zoom, Zalo vẫn im

**Google Meet:** ở màn hình chờ trước khi vào họp, bấm mũi tên ở phần micro để chọn đúng thiết bị rồi nói thử. Thanh micro nhúc nhích là được. Không nhúc nhích thì mở **Cài đặt > Quyền riêng tư và bảo mật > Cài đặt trang web > Micrô** của Chrome, xem trang Meet có bị xếp vào nhóm không được phép không.

**Zalo trên máy tính:** Zalo cho biết cuộc gọi sẽ không chạy được nếu một ứng dụng khác đang giữ micro. Thoát hết Zoom, Meet, phần mềm thu âm rồi gọi lại. Vẫn im thì thoát hẳn Zalo và mở lại.

**Zoom:** bấm ảnh đại diện, vào **Settings > Audio**. Ở phần **Microphone**, chọn đúng tên micro rồi bấm **Test microphone**. Zoom thu lại và phát cho bạn nghe.

**Teams:** bấm dấu ba chấm, vào **Cài đặt > Thiết bị** (Settings > Devices), chọn micro trong danh sách. Bản cài trên máy tính có nút gọi thử (**Make a test call**) để nghe lại giọng mình.

## Windows không thấy micro thì sao?

Tai nghe có dây thì rút ra cắm lại, đổi sang cổng khác. Tai nghe một giắc tròn 3,5 mm cắm vào máy bàn có hai lỗ riêng thì chỉ nghe được mà không nói được, trừ khi có đầu chia. Tai nghe Bluetooth thì xem nó có đang bắt với điện thoại không.

Micro liền máy biến mất thì cài lại driver âm thanh:

1. Vào **Trình quản lý Thiết bị** (Device Manager) từ menu chuột phải của nút Start.
2. Mở mục **Bộ điều khiển âm thanh, video và trò chơi** (Sound, video and game controllers).
3. Bấm chuột phải vào thiết bị âm thanh, chọn **Gỡ cài đặt thiết bị** (Uninstall device). Lúc này loa cũng tạm mất tiếng, đừng hoảng.
4. Khởi động lại. Windows tự cài lại driver.

Khởi động xong mà vẫn trống, quay lại mục đó, bấm chuột phải chọn **Quét các thay đổi phần cứng** (Scan for hardware changes). Sau cùng mới tải driver âm thanh ở trang hỗ trợ của hãng máy.

Cài lại rồi mà tai nghe ngoài thu được, micro liền máy thì không, khả năng cao là micro trong máy hỏng. Dùng tai nghe hoặc micro USB là xong việc, chưa cần mở máy.

## Nghe được nhưng vọng, rè

Vọng thường do hai máy trong cùng phòng đều mở loa và micro. Chỉ để một máy mở tiếng, hoặc đeo tai nghe. Rè thì đưa micro ra xa quạt, đừng để sát miệng, rồi hạ âm lượng đầu vào xuống một chút và thu thử lại.

## Liên quan gì tới bạn

Giờ học hoặc buổi họp quan trọng thì mở phòng sớm 10 phút, thu thử đúng chiếc tai nghe sẽ dùng. Đổi tai nghe giữa chừng là lúc máy hay nhảy sang micro khác.

Cả phòng họp dùng chung một laptop thì đặt máy giữa bàn, người nói quay về phía nó. Micro liền máy thu xa kém, ngồi cuối bàn thì bên kia nghe câu được câu mất dù máy không lỗi gì. Gặp cảnh này, một chiếc micro để bàn có ích hơn đem máy đi sửa.

## Nguồn

- [Microsoft – Khắc phục sự cố micrô](https://support.microsoft.com/vi-vn/windows/hardware/drivers/fix-microphone-problems): quyền micro, thu thử, âm lượng đầu vào, cài lại driver âm thanh.
- [Google – Kết nối video và âm thanh trong Google Meet](https://support.google.com/meet/answer/10409699?hl=vi): chọn và thử micro trước khi vào họp.
- [Google – Sử dụng camera và micrô trong Chrome](https://support.google.com/chrome/answer/2693767?hl=vi&co=GENIE.Platform%3DDesktop): quyền micro cho từng trang web.
- [Zoom – Testing your audio settings for Zoom meetings](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0062765): chọn và thử micro trong Zoom.
- [Microsoft – Quản lý cài đặt âm thanh trong các cuộc họp Teams](https://support.microsoft.com/vi-vn/teams/meetings/manage-audio-settings-in-microsoft-teams-meetings): chọn micro, gọi thử trong Teams.
- [Zalo – Cách khắc phục lỗi không gọi được trên Zalo PC](https://help.zalo.me/huong-dan/chuyen-muc/nhan-tin-va-goi/khac-phuc-loi-goi-dien/cach-khac-phuc-loi-khong-goi-duoc-tren-zalo-pc/): quyền micro, ứng dụng khác đang giữ micro.
