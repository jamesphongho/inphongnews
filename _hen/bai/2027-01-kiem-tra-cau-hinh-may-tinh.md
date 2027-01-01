---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Cách kiểm tra cấu hình máy tính: CPU, RAM, ổ cứng, card
duong_dan: kiem-tra-cau-hinh-may-tinh
tu_khoa: kiểm tra cấu hình máy tính
mo_ta: Cách kiểm tra cấu hình máy tính Windows 10, 11 bằng công cụ có sẵn. Xem đúng đời CPU, số khe RAM, ổ SSD hay HDD, card đồ họa và cách đọc từng con số.
sapo: Để kiểm tra cấu hình máy tính, bấm Ctrl + Shift + Esc rồi mở thẻ Performance. Ở đó có đủ tên CPU, dung lượng RAM, loại ổ cứng và card đồ họa, không cần cài thêm gì.
ngay_dang: 2027-01-10
dang_luc: 2027-01-10T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn kiểm tra cấu hình máy tính
---
## Xem nhanh CPU, RAM và bản Windows ở đâu?

Xem trong mục **Giới thiệu** của Windows. Chỗ này gọn nhất khi có người hỏi "máy em RAM mấy, chip gì".

1. Bấm chuột phải vào nút **Start**, chọn **Cài đặt** (Settings).
2. Vào **Hệ thống** (System), kéo xuống chọn **Giới thiệu** (About).
3. Ở phần **Thông số kỹ thuật của thiết bị** (Device specifications), đọc ba dòng: bộ xử lý (Processor), RAM đã cài, loại hệ thống 32 hay 64 bit.

Kéo xuống thêm là tới tên và phiên bản Windows. Tên kiểu máy nằm ở phía trên, ngay dưới tên thiết bị.

Trang này không cho biết còn khe RAM trống không, và thường cũng không nói ổ cứng loại gì. Muốn biết thì mở Task Manager.

## Kiểm tra cấu hình máy tính bằng Task Manager

Bấm **Ctrl + Shift + Esc** để mở **Trình quản lý Tác vụ** (Task Manager). Cửa sổ nhỏ xíu thì bấm **More details** (Chi tiết hơn). Sau đó chọn thẻ **Performance** (Hiệu suất). Windows 11 để thẻ này thành biểu tượng ở cột bên trái.

Bấm từng mục và nhìn góc phải phía trên, rồi các dòng nhỏ bên dưới:

| Bấm vào | Đọc dòng nào | Cho biết gì |
|---|---|---|
| CPU | Tên ở góc trên, Cores, Logical processors | Đời chip, số nhân, số luồng |
| Memory (Bộ nhớ) | Tổng GB, Speed, Slots used | Dung lượng, tốc độ, số khe đã cắm |
| Disk 0, Disk 1 (Đĩa) | Chữ SSD hoặc HDD dưới tên ổ | Loại ổ và dung lượng |
| GPU 0, GPU 1 | Tên card, Dedicated GPU memory | Card đồ họa và bộ nhớ riêng |

Windows tiếng Việt có thể dịch các tên này, bạn cứ so theo vị trí. Dòng **Slots used** ghi `1 of 2` nghĩa là máy có hai khe, mới cắm một. Laptop RAM hàn vào bo mạch có khi cũng hiện số khe, nên trước khi mua RAM hãy tra đúng kiểu máy trên trang của hãng.

## Đọc các con số sao cho đúng?

**CPU:** chữ "Core i5" chưa nói được nhiều. Với các chip Intel Core i, hãy nhìn cụm số phía sau. `i5-5200U` là đời 5, `i5-1235U` là đời 12. Hai máy cùng rao "i5" có thể cách nhau nhiều năm.

**RAM:** máy 8 GB mà Windows ghi dùng được 7,8 GB hoặc thấp hơn là bình thường. Phần thiếu đã để dành cho phần cứng, nhiều nhất là card đồ họa tích hợp.

**Ổ cứng:** số GB trong Windows luôn nhỏ hơn số trên hộp. Hãng tính 1 GB là 1 tỷ byte, Windows chia cho 1.073.741.824. Tính ra như sau:

| Ghi trên hộp | Windows hiện khoảng |
|---|---|
| 256 GB | 238 GB |
| 512 GB | 477 GB |
| 1 TB | 931 GB |

Ổ 512 GB mà chỉ thấy 477 GB là đủ, không ai ăn bớt. Nếu nhìn ổ C thấy ít hơn nữa thì có thể ổ đã chia thành C và D.

**Card đồ họa:** laptop có GPU 0 và GPU 1 thường là một card tích hợp và một card rời. Mục **Shared GPU memory** là phần mượn từ RAM, đừng cộng nó vào bộ nhớ của card.

## Muốn biết kỹ hơn thì mở gì?

Hai công cụ này cũng có sẵn. Bấm **Windows + R**, gõ lệnh rồi nhấn Enter:

- `msinfo32` mở **Thông tin Hệ thống** (System Information). Xem được kiểu máy (System Model), bo mạch chủ (BaseBoard), phiên bản BIOS. Cần tìm RAM hay linh kiện đúng máy thì lấy tên ở đây.
- `dxdiag` mở công cụ chẩn đoán DirectX. Thẻ **Display** ghi tên card đồ họa, thẻ **System** ghi phiên bản DirectX. Game thường hỏi hai thứ này.

Mục nào trống hoặc ghi "To be filled by O.E.M." là nhà lắp ráp không khai tên, hay gặp ở máy bàn ráp. Lúc đó chỉ còn cách đọc nhãn in trên linh kiện.

Task Manager không hiện GPU thì mở `dxdiag` để xem thay. Card chỉ ghi **Microsoft Basic Display Adapter** nghĩa là Windows đang dùng trình điều khiển tạm. Vào Windows Update kiểm tra bản cập nhật, hoặc tải từ trang hãng làm ra máy.

## Liên quan gì tới bạn

Đi mua laptop cũ, bạn tự kiểm được trong hai phút, không cần rành máy. Mở Task Manager ngay tại chỗ rồi so ba thứ với lời rao:

- Cụm số sau chữ i5, i7 hay Ryzen có đúng như tin đăng không.
- Ổ ghi SSD hay HDD, dung lượng có khớp bảng trên không.
- RAM đủ số GB chưa, còn khe trống để nâng sau này không.

Chụp lại các màn hình đó và nhờ người bán ghi cấu hình vào giấy bảo hành. Khi đem máy đi sửa cũng nên chụp trước một bộ. Lúc nhận máy về, mở lại so từng dòng là biết linh kiện có bị đổi không.

Còn nếu bạn hỏi mua RAM, SSD qua mạng, gửi cho người bán ảnh mục Memory và tên kiểu máy trong `msinfo32`. Họ sẽ đỡ phải đoán, bạn đỡ phải đổi hàng.

## Nguồn

- [Microsoft – Tìm thông tin về thiết bị Windows của bạn](https://support.microsoft.com/vi-vn/windows/experience/find-information-about-your-windows-device): đường vào mục Giới thiệu, thông số thiết bị và phần lưu trữ.
- [Microsoft – Công cụ cấu hình hệ thống trong Windows](https://support.microsoft.com/vi-vn/windows/experience/system-configuration-tools-in-windows): cách mở Trình quản lý Tác vụ và Thông tin Hệ thống.
- [Microsoft – Which version of DirectX is on your PC?](https://support.microsoft.com/en-us/windows/hardware/display-graphics/which-version-of-directx-is-on-your-pc): cách mở `dxdiag` và xem phiên bản DirectX.
- [HP – How to Check Your PC's Specs and What They Mean](https://www.hp.com/in-en/tech-takes/desktops/explainer/how-to-check-pc-specs-what-they-mean.html): thẻ Performance cho biết CPU, RAM, GPU và ổ SSD hay HDD, thẻ Display của `dxdiag`.
