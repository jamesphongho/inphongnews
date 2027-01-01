---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Wi-Fi bị yếu trong nhà: cách đặt router và chọn băng tần
duong_dan: wi-fi-bi-yeu
tu_khoa: Wi-Fi bị yếu
mo_ta: Wi-Fi bị yếu ở vài phòng: cách đo từng chỗ bằng lệnh có sẵn, đặt lại router, chọn 2,4 hay 5 GHz và khi nào cần bộ kích sóng, mesh hoặc kéo dây.
sapo: Wi-Fi bị yếu thì dời router ra giữa nhà, kê cao, tránh tủ kín và đồ kim loại. Ngồi gần thì dùng băng tần 5 GHz, cách vài bức tường thì chuyển sang 2,4 GHz để bắt sóng xa hơn.
ngay_dang: 2027-01-30
dang_luc: 2027-01-30T19:00+07:00
anh_alt: Ảnh bìa hướng dẫn đặt router khi Wi-Fi bị yếu
---
## Wi-Fi bị yếu thật hay mạng đang chậm?

Đứng cách router chừng 2 mét, mở một video. Chỗ này cũng chậm thì lỗi ở đường truyền, ở router, hoặc nhà đang có người tải nặng. Dời router không giúp được.

Gần router thì nhanh, vào phòng trong mới chậm, lúc đó đúng là sóng yếu. Đo cho rõ bằng laptop:

1. Ngồi ở phòng cần đo, mở **Command Prompt** (gõ `cmd` vào ô tìm kiếm).
2. Gõ lệnh dưới, nhấn Enter:

`netsh wlan show interfaces`

3. Ghi lại dòng **Signal** (tín hiệu, tính bằng phần trăm) và **Channel** (kênh).

Windows 11 đời mới có thể báo từ chối truy cập (Access is denied). Lúc đó vào **Cài đặt > Quyền riêng tư & bảo mật > Vị trí** (Location), bật quyền vị trí rồi gõ lại. Đo xong tắt đi cũng được.

Lập một bảng nhỏ cho nhà mình. Các số trong bảng là ví dụ tự đặt cho căn nhà ống ba tầng:

| Chỗ đo | Signal trước | Signal sau khi dời router |
|---|---|---|
| Phòng khách, cạnh router | 99% | 95% |
| Bếp cuối nhà | 45% | 70% |
| Phòng ngủ tầng 2 | 38% | 72% |
| Phòng ngủ tầng 3 | 15% | 35% |

Nhìn bảng này, bạn biết tầng 2 chỉ cần dời router, còn tầng 3 phải thêm thiết bị. Lệnh chỉ đo sóng. Muốn biết tốc độ thì chạy thêm một trang đo tốc độ ở cùng chỗ.

## Đặt lại router, việc không tốn đồng nào

Thợ lắp mạng thường để modem ngay chỗ dây quang vào nhà, tức là sát cửa. Nửa vùng sóng vì thế tỏa ra đường. Chỗ tốt hơn:

- **Gần giữa khu vực bạn dùng mạng nhiều nhất.** Không cần đúng giữa căn nhà.
- **Trên cao, thoáng.** Nóc tủ sách hoặc gắn tường đều được, đừng để sát đất.
- **Ngoài tủ kệ.** Giấu trong tủ tivi cho gọn thì sóng bị chặn mà router còn bí hơi.
- **Xa vật cản nặng:** tủ lạnh, tủ sắt, gương lớn, bể cá, mặt sau tivi.
- **Xa lò vi sóng.** Nó gây nhiễu băng tần 2,4 GHz khi chạy.

Router có râu ăng ten thì nhà một tầng để râu dựng thẳng. Nhà hai tầng thì TP-Link khuyên đặt router thật cao ở tầng trệt, để râu theo các hướng khác nhau cho sóng lên được tầng trên. Từ ba tầng trở lên, một router khó phủ đủ.

Dây quang mảnh, gập gắt là hỏng. Cần dời xa thì gọi nhà mạng, hoặc để nguyên modem và nối một router khác bằng dây mạng ra vị trí mới.

Dời xong, đo lại các chỗ cũ. Số tăng ở chỗ cần là đạt.

## Chọn băng tần 2,4 GHz hay 5 GHz?

| | 2,4 GHz | 5 GHz |
|---|---|---|
| Tầm xa, xuyên tường | Tốt hơn | Kém hơn |
| Tốc độ | Thấp hơn | Cao hơn |
| Nhiễu từ hàng xóm, Bluetooth, lò vi sóng | Nhiều | Ít hơn |
| Hợp với | Phòng xa, camera, ổ cắm thông minh | Xem phim, họp, chơi game cùng phòng |

Danh sách Wi-Fi có hai tên, một tên kèm chữ 5G, thì đó là hai băng tần của cùng router. Chữ 5G ở đây là 5 GHz, không liên quan tới mạng 5G của điện thoại. Ở phòng xa mà máy cứ bám tên 5G, hãy chuyển sang tên kia.

Router chỉ hiện một tên thì máy tự chọn. Muốn tự tay chọn, vào trang quản lý router và đặt hai tên khác nhau. Địa chỉ trang và mật khẩu quản lý thường in dưới đáy máy.

Một số router có thêm băng tần 6 GHz. Nó nhanh khi ở gần nhưng xuyên tường kém nhất, nên không cứu được phòng xa.

## Sóng đầy vạch mà vẫn giật

Chung cư, dãy trọ có hàng chục Wi-Fi chen nhau. Sóng mạnh mà kênh đông thì vẫn chậm, như nói chuyện giữa chợ.

Trong trang quản lý router, với 2,4 GHz hãy chọn kênh **1, 6 hoặc 11**, ba kênh này không chồng lên nhau. Chọn kênh ít mạng hàng xóm nhất. Không có ứng dụng quét Wi-Fi thì thử mỗi kênh một buổi tối, giữ kênh nào êm nhất. Với 5 GHz, để tự động thường ổn.

Đổi kênh làm cả nhà rớt mạng chừng một phút, nên chọn lúc không ai đang họp. Chụp lại cài đặt cũ trước khi đổi để còn đường quay về.

## Khi nào cần mua thêm thiết bị?

Dời chỗ và đổi băng tần rồi mà vẫn có phòng yếu thì chọn theo nhà:

- **Một góc yếu:** bộ kích sóng (extender). Đặt ở khoảng giữa router và phòng yếu, nơi sóng vẫn còn tốt. Đặt ngay trong phòng yếu thì nó chỉ phát lại thứ sóng yếu đó. TP-Link cho biết loại này có thể làm tốc độ giảm khoảng một nửa.
- **Nhiều phòng, nhiều tầng:** bộ mesh, gồm vài cục phát chung một tên Wi-Fi, đi tới đâu máy tự chuyển tới đó.
- **Tường bê tông dày, cần ổn định:** kéo dây mạng lên từng tầng rồi gắn bộ phát ở đó. Công đi dây tốn lúc đầu nhưng ít hụt tốc độ nhất.

Máy bàn, tivi đứng yên một chỗ thì cắm dây luôn, nhường sóng cho điện thoại.

Chỉ một máy bắt yếu còn máy khác cạnh bên vẫn mạnh thì lỗi ở máy đó. Mua thêm router lúc này là phí.

## Liên quan gì tới bạn

Nhà ống dài, tường gạch, sàn bê tông là kiểu khó cho Wi-Fi: router ở cửa trước thì tầng trên và bếp sau thường rất yếu sóng. Đang xây hay sửa nhà, dặn thợ đi sẵn một ống dây mạng lên mỗi tầng, kèm ổ điện gần trần cầu thang. Làm lúc này nhẹ công hơn đục tường về sau.

Thuê trọ thì hỏi chủ nhà vị trí router trước khi nhận phòng, và chạy lệnh đo ngay tại giường, tại bàn học. Nhờ nhà mạng đặt thêm bộ phát thì hỏi rõ: cục này nối dây hay bắt sóng lại, và hết hợp đồng có phải trả không.

## Nguồn

- [Microsoft – Wi-Fi và cách bố trí trong nhà bạn](https://support.microsoft.com/vi-vn/windows/experience/connectivity-networking/wi-fi-and-your-home-layout): so sánh băng tần, kênh 1, 6, 11, cách dời bộ phát.
- [TP-Link – Where to Place Your Wi-Fi Router for the Best Signal](https://www.tp-link.com/us/blog/2480/where-to-place-your-wi-fi-router-for-the-best-signal/): vị trí đặt, vật cản, hướng ăng ten.
- [TP-Link – How to Fix a Weak Wi-Fi Signal in Your Home](https://www.tp-link.com/us/blog/2587/how-to-fix-a-weak-wi-fi-signal-in-your-home/): bộ kích sóng và mesh khác nhau thế nào.
- [Microsoft Learn – netsh wlan](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-wlan): lệnh xem kết nối Wi-Fi đang dùng.
- [Microsoft – Giới thiệu về Liên kết Windows Mixed Reality](https://support.microsoft.com/vi-vn/windows/experience/compatibility/about-windows-mixed-reality-link): cách đọc dòng Signal theo phần trăm.
- [Microsoft Learn – Changes to API behavior for Wi-Fi access and location](https://learn.microsoft.com/en-us/windows/win32/nativewifi/wi-fi-access-location-changes): vì sao xem thông tin Wi-Fi cần quyền vị trí.
