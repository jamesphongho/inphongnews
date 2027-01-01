---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Ổ cứng SSD là gì, khác HDD và NVMe ra sao?
duong_dan: o-cung-ssd-la-gi
tu_khoa: ổ cứng SSD là gì
mo_ta: Ổ cứng SSD là gì, vì sao nhanh hơn HDD, NVMe và SATA khác nhau chỗ nào? Kèm bảng thời gian chép tệp, cách xem máy đang dùng loại ổ nào trên Windows.
sapo: Ổ cứng SSD là gì? Là ổ lưu dữ liệu bằng chip nhớ, không có đĩa quay như HDD nên lấy tệp nhanh hơn nhiều. NVMe cũng là SSD, nhưng nối với máy bằng đường truyền rộng hơn.
ngay_dang: 2027-01-06
dang_luc: 2027-01-06T07:00+07:00
anh_alt: Ảnh bìa bài giải thích ổ cứng SSD là gì
---
## Ổ cứng SSD là gì, khác HDD thế nào?

Cả hai đều là kho chứa Windows, ứng dụng, ảnh và tài liệu. Tắt máy thì hàng trong kho vẫn còn. Chúng khác nhau ở cách lấy hàng ra.

HDD giống cái kho chỉ có một người giữ kho. Dữ liệu nằm trên đĩa từ quay tròn, một đầu đọc phải di chuyển tới đúng chỗ rồi chờ đĩa quay tới. Cần một tệp lớn nằm liền một dãy thì ổn. Cần hàng nghìn tệp nhỏ nằm rải rác, như lúc bật Windows, thì người giữ kho chạy tới chạy lui mãi.

SSD là kho mà ngăn nào cũng mở được ngay, khỏi phải đi. Dữ liệu nằm trong chip nhớ flash, không có bộ phận nào chuyển động.

| | HDD | SSD |
|---|---|---|
| Lưu bằng | Đĩa từ quay | Chip nhớ flash |
| Mở máy, mở ứng dụng | Chậm | Nhanh hơn nhiều |
| Khi bị va, rơi | Dễ hỏng hơn vì có phần chuyển động | Chịu tốt hơn |
| Tiếng ồn | Có tiếng quay, tiếng lách cách | Êm |
| Hợp để | Cất phim, ảnh, bản sao lưu lớn | Cài Windows, ứng dụng, tệp đang làm |

## SATA, NVMe và M.2 là gì?

Ba chữ này hay bị trộn lẫn. Vẫn cái kho ấy, giờ nhìn ra cổng:

- **SATA** là cổng cũ, làm từ thời ổ đĩa quay. SSD dùng cổng này tối đa khoảng 550 MB mỗi giây.
- **NVMe** là cách truyền làm riêng cho bộ nhớ flash, đi qua đường PCIe mà card đồ họa cũng dùng. Cổng rộng nhiều làn nên hàng ra nhanh hơn nhiều lần.
- **M.2** chỉ là hình dáng: một thanh mỏng cắm thẳng vào bo mạch. Thanh M.2 có thể là NVMe, cũng có thể là SATA.

Vì vậy câu "SSD hay NVMe nhanh hơn" hơi lệch. Ổ NVMe nào cũng là SSD. Câu nên hỏi là SSD SATA hay SSD NVMe.

## Nhanh hơn bao nhiêu, tính ra phút?

Lấy một thư mục video 50 GB làm ví dụ. Tốc độ đem tính là mức cao nhất HP nêu cho từng loại ổ. Với HDD, hãng ghi khoảng 100 đến 150 MB/giây.

| Loại ổ | Tốc độ đem tính | 50 GB mất khoảng |
|---|---|---|
| HDD | 150 MB/giây | 5 phút rưỡi |
| SSD SATA | 550 MB/giây | 1 phút rưỡi |
| SSD NVMe PCIe 3.0 | 3.500 MB/giây | 14 giây |
| SSD NVMe PCIe 4.0 | 7.000 MB/giây | 7 giây |

Ngoài đời sẽ lâu hơn bảng này, nhất là khi chép nhiều tệp nhỏ hoặc chép sang một chiếc USB chậm. Ổ nhanh tới đâu cũng phải đợi đầu bên kia.

HP cũng lưu ý: trong việc hằng ngày, bước từ HDD lên SSD loại nào cũng dễ nhận ra hơn nhiều so với bước từ đời NVMe này sang đời NVMe kế tiếp. Mở Word, lướt web thì SSD SATA đã thấy khác hẳn HDD. NVMe đáng tiền khi bạn thường chép, dựng video nặng.

## Máy mình đang dùng loại nào?

1. Bấm chuột phải vào nút **Start**, chọn **Task Manager** (Trình quản lý Tác vụ).
2. Chọn thẻ **Hiệu suất** (Performance).
3. Bấm vào **Ổ đĩa** (Disk) ở cột trái. Dưới tên ổ có ghi SSD hoặc HDD.

Máy có hai ổ thì xem cả hai. Hay gặp nhất là một SSD nhỏ chứa Windows và một HDD lớn chứa tài liệu. Nếu ổ C đang là HDD, bạn đã tìm ra lý do máy bật lâu.

## SSD có mau hỏng không?

Chip flash chịu được số lần ghi có hạn. Hãng ghi giới hạn ấy bằng chỉ số TBW, tức tổng số terabyte được phép ghi. Với việc thường ngày, HP cho biết SSD đời mới thường bền hơn cả chiếc máy chứa nó.

Hai điều nên nhớ:

- **Đừng lo chuyện chống phân mảnh.** Công cụ Tối ưu hóa Ổ đĩa của Windows biết ổ nào là SSD và chỉ gửi lệnh dọn dẹp (trim) cho ổ đó. Mặc định nó tự chạy mỗi tuần một lần, cứ để yên.
- **Vẫn phải sao lưu.** Ổ loại nào cũng có lúc hỏng. Ảnh gia đình, sổ sách chỉ có một bản trên SSD thì vẫn đang liều.

## Đổi HDD sang SSD có mất Windows bản quyền không?

Thường là không. Windows 11 kích hoạt bằng giấy phép số gắn với phần cứng của máy. Microsoft nêu thay bo mạch chủ là thay đổi lớn, có thể phải kích hoạt lại. Trước khi thay ổ, mở **Cài đặt > Hệ thống > Kích hoạt** (Settings > System > Activation) trên Windows 11 và xem giấy phép đã liên kết với tài khoản Microsoft chưa. Liên kết rồi thì có trục trặc vẫn kích hoạt lại được.

Còn dữ liệu là chuyện khác. Chép tài liệu sang một ổ rời trước khi ai đó đụng vào máy, kể cả khi thợ nói sẽ chuyển nguyên Windows cũ qua.

## Liên quan gì tới bạn

Nhiều laptop văn phòng cũ vẫn đang chạy HDD. Trước khi mua thanh SSD về gắn, tra đúng mã máy trên trang của hãng để biết ba điều: máy có khe M.2 không, khe đó nhận NVMe hay chỉ SATA, thanh dài cỡ nào (ghi kiểu 2280, tức rộng 22 mm, dài 80 mm). Cắm thanh NVMe vào khe chỉ nhận SATA thì máy không thấy ổ.

Máy chỉ có khoang ổ 2,5 inch thì chọn SSD SATA 2,5 inch. Ổ HDD cũ tháo ra đừng vứt, lắp vào hộp đựng ổ cứng là có chỗ cất bản sao lưu. Ổ cũ từng bật BitLocker thì tìm sẵn khóa khôi phục, vì gắn sang chỗ khác nó sẽ hỏi khóa mới cho mở.

## Nguồn

- [HP – Storage: SSD vs. HDD, NVMe, SATA & M.2](https://www.hp.com/us-en/tech-takes/components/glossary/storage.html): khác nhau giữa SSD và HDD, tốc độ từng loại, khe M.2, chỉ số TBW.
- [IBM – SSD vs. NVMe](https://www.ibm.com/think/topics/ssd-vs-nvme): ổ NVMe nào cũng là SSD, chiều ngược lại thì không.
- [HP – How to Check Your PC's Specs](https://www.hp.com/us-en/tech-takes/desktops/explainer/how-to-check-pc-specs-what-they-mean.html): xem loại ổ trong Task Manager, tốc độ HDD.
- [Microsoft – Defragment / optimize your data drives in Windows](https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/defragment-optimize-your-data-drives-in-windows): Windows xử lý SSD và HDD khác nhau, lịch tự chạy mỗi tuần.
- [Microsoft – Reactivating Windows after a hardware change](https://support.microsoft.com/en-us/windows/activation/reactivating-windows-after-a-hardware-change): giấy phép số gắn với phần cứng, cách liên kết tài khoản.
- [Microsoft Learn – BitLocker recovery overview](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview): chuyển ổ có BitLocker sang máy khác thì bị hỏi khóa.
