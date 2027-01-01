---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: NPU là gì, mua laptop có cần chip NPU không?
duong_dan: npu-la-gi
tu_khoa: NPU là gì
mo_ta: NPU là gì, khác CPU và GPU ra sao, 40 TOPS dùng để làm gì? Cách xem máy bạn có NPU chưa và ai nên ưu tiên RAM, ổ cứng trước khi chọn laptop AI.
sapo: NPU là gì? Là bộ xử lý chuyên chạy việc AI ngay trên máy mà ít tốn pin. Chỉ dùng web, Office, ChatGPT thì chưa cần chọn laptop vì nó.
ngay_dang: 2027-01-07
dang_luc: 2027-01-07T19:00+07:00
anh_alt: Ảnh bìa bài giải thích NPU là gì trên laptop
---
## NPU là gì?

Nồi cơm điện chỉ biết nấu cơm. Nhưng vo gạo, bấm nút là bạn đi làm chuyện khác, bếp vẫn trống, cơm vẫn chín, lại đỡ tốn điện hơn canh một nồi trên bếp lớn.

NPU trong máy tính là cái nồi như vậy. Tên đầy đủ là Neural Processing Unit, bộ xử lý nơ-ron. Nó được làm ra để chạy các phép tính của mô hình AI: làm mờ phông nền khi họp, dịch phụ đề, làm nét ảnh.

Những việc đó CPU (bộ xử lý chính) và GPU (chip đồ họa) cũng làm được. NPU làm với ít điện hơn, nên máy đỡ hao pin và hai con chip kia rảnh tay.

NPU thường nằm chung trong con chip với CPU. Bạn không mua rời để cắm thêm vào laptop cũ như thêm thanh RAM.

## Số TOPS trên tờ quảng cáo nghĩa là gì?

TOPS là số nghìn tỷ phép tính mỗi giây. NPU 40 TOPS làm được khoảng 40 nghìn tỷ phép tính AI trong một giây.

Hai mốc đáng nhớ, theo trang cấu hình của Microsoft:

- **Từ 10 TOPS:** dùng được nhóm hiệu ứng camera cơ bản của Windows Studio Effects, gồm tự căn khung hình, làm mờ nền, chỉnh ánh mắt, lọc giọng nói.
- **Từ 40 TOPS:** đủ phần NPU để làm Copilot+ PC. Máy còn phải có RAM 16 GB và ổ 256 GB trở lên.

Cửa hàng ghi "laptop AI" chưa chắc là Copilot+ PC. Có máy mang NPU 40 TOPS nhưng chỉ 8 GB RAM, và Microsoft nói thẳng máy như vậy không được tính. Con số TOPS cũng chỉ đo phần NPU, không cho biết máy mở Excel nhanh hay chậm.

## Có NPU thì làm thêm được gì?

Tính tới tháng 1/2027, vài tính năng chỉ có trên Copilot+ PC:

| Tính năng | Làm gì | Lưu ý cho người Việt |
|---|---|---|
| Live Captions | Phụ đề và dịch lời nói đang phát | Nghe tiếng Việt dịch ra phụ đề tiếng Anh được. Chưa dịch ngược ra tiếng Việt |
| Recall | Tìm lại thứ từng mở trên màn hình | Tiếng Việt không có trong danh sách ngôn ngữ được tối ưu |
| Tìm kiếm Windows cải tiến | Gõ ý để tìm tệp | Cũng chưa có tiếng Việt trong danh sách |
| Làm nét ảnh trong Photos | Phóng ảnh nhỏ cho rõ hơn | Dùng được với ảnh, ít vướng ngôn ngữ |

Cột bên phải là chỗ tờ rơi hay bỏ qua. Nhiều tính năng đẹp trên video giới thiệu lại chạy tốt nhất với tiếng Anh, tiếng Nhật hay tiếng Pháp.

Được cái, việc chạy trên NPU có thể làm khi không có mạng, và ít phải gửi dữ liệu của bạn lên máy chủ.

## ChatGPT, Gemini có cần NPU không?

Không. Khi bạn hỏi chatbot trên trình duyệt, phần tính toán nằm ở máy chủ của hãng. Laptop năm năm tuổi có mạng ổn vẫn nhận câu trả lời như laptop mới.

NPU chỉ có ích khi phần mềm được viết để dùng nó. Microsoft ghi trong tài liệu cho lập trình viên là phần mềm phải được lập trình riêng thì mới tận dụng được con chip này.

## Máy mình có NPU chưa?

Xem trên Windows 11:

1. Nhấn **Ctrl + Shift + Esc** mở **Task Manager** (Trình quản lý Tác vụ).
2. Chọn thẻ **Hiệu suất** (Performance).
3. Nhìn cột bên trái. Có dòng **NPU** nằm cùng CPU, Bộ nhớ, GPU là máy có.

Không thấy dòng đó thì nhiều khả năng máy không có. Máy mới mua mà tờ cấu hình ghi có NPU thì chạy **Windows Update** rồi xem lại, sau đó hỏi nơi bán.

Đồ thị NPU nằm im ở 0% cũng là chuyện thường. Mở camera có bật hiệu ứng làm mờ nền thì nó mới nhúc nhích.

## Ai nên quan tâm tới NPU khi mua laptop?

Bảng này là gợi ý của In-Phong:

| Bạn là | Nên ưu tiên |
|---|---|
| Học sinh, văn phòng, bán hàng online | RAM 16 GB, ổ SSD, pin, bàn phím. NPU có thì tốt |
| Họp online cả ngày | NPU từ 10 TOPS để lọc ồn, mờ nền mà máy đỡ nóng |
| Dựng video, chơi game | GPU trước, NPU sau |
| Thích chạy AI trên máy, không muốn gửi dữ liệu đi | Copilot+ PC, và hỏi rõ phần mềm mình dùng có hỗ trợ NPU không |
| Định dùng máy 5 đến 6 năm | Hai máy ngang nhau mọi thứ thì lấy máy có NPU |

## Liên quan gì tới bạn

Nghe tư vấn "máy này có AI", bạn hỏi lại ba câu: NPU bao nhiêu TOPS, máy có phải Copilot+ PC không, tính năng nào dùng được với tiếng Việt. Người bán mở được tính năng đó ngay tại quầy thì hãy tính tiếp.

Ngân sách chỉ đủ chọn một trong hai, máy 16 GB RAM không có NPU và máy 8 GB RAM có NPU, thì máy 16 GB dễ chịu hơn trong việc hằng ngày.

## Nguồn

- [Microsoft – Windows 11 Specs and System Requirements](https://www.microsoft.com/en-us/windows/windows-11-specifications): mốc 10 và 40 TOPS, yêu cầu Copilot+ PC, ngôn ngữ của từng tính năng.
- [Microsoft Learn – Copilot+ PCs developer guide](https://learn.microsoft.com/en-us/windows/ai/npu-devices/): NPU là gì, xem NPU trong Task Manager, phần mềm phải viết riêng.
- [Microsoft – Sử dụng phụ đề trực tiếp để hiểu rõ hơn về âm thanh](https://support.microsoft.com/vi-vn/accessibility/windows/use-live-captions-to-better-understand-audio): ngôn ngữ Live Captions dịch được, có tiếng Việt sang tiếng Anh.
- [ASML – The basics of microchips](https://www.asml.com/en/technology/all-about-microchips/microchip-basics): NPU là loại chip xử lý làm riêng cho việc AI, bên cạnh CPU và GPU.
