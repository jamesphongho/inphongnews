---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: GPU là gì, khác CPU thế nào và vì sao AI cần nó?
duong_dan: gpu-la-gi
tu_khoa: GPU là gì
mo_ta: GPU là gì, khác CPU ra sao, vì sao AI cần tới nó? Giải thích bằng chuyện nấu cỗ, kèm cách xem máy bạn có GPU rời không và khi nào mới cần mua.
sapo: GPU là gì? Là bộ xử lý có rất nhiều nhân nhỏ cùng làm một lúc, ban đầu dùng để vẽ hình lên màn hình. AI cần nó vì phải tính hàng tỷ phép giống nhau, chia ra làm song song thì nhanh.
ngay_dang: 2027-01-09
dang_luc: 2027-01-09T07:00+07:00
anh_alt: Ảnh bìa bài giải thích GPU là gì
---
## GPU là gì, khác CPU chỗ nào?

Nhà có đám giỗ hai trăm khách. Trong bếp có một bếp trưởng rất giỏi: nêm nước, canh lửa, xử lý chuyện phát sinh, món nào cũng làm được. Ngoài sân có ba chục người ngồi nhặt rau. Từng người chỉ biết nhặt rau, nhưng cả nhóm làm cùng lúc nên mấy chục ký rau xong rất nhanh.

Bếp trưởng là **CPU** (bộ xử lý trung tâm). CPU có ít nhân, nhân nào cũng khỏe, hợp với việc phải làm lần lượt: mở ứng dụng, tính công thức Excel, phản hồi khi bạn gõ phím.

Nhóm nhặt rau là **GPU** (bộ xử lý đồ họa). GPU có hàng trăm tới hàng nghìn nhân nhỏ, làm cùng một kiểu việc trên nhiều mẩu dữ liệu.

| | CPU | GPU |
|---|---|---|
| Số nhân | Ít | Hàng trăm tới hàng nghìn |
| Giỏi về | Việc nối tiếp, nhiều tình huống | Việc giống nhau, chia nhỏ được |
| Ví dụ | Chạy Windows, Word, trình duyệt | Vẽ khung hình game, xuất video, chạy AI |

Nhóm nhặt rau đông tới đâu cũng không thay được bếp trưởng. Máy tính cần cả hai.

## Vì sao ban đầu GPU chỉ lo hình ảnh?

Một màn hình Full HD có hơn 2 triệu điểm ảnh. Chơi game 60 khung hình mỗi giây thì cứ mỗi giây phải tính màu cho chừng 124 triệu lượt điểm. Điểm này không cần đợi điểm kia tính xong, nên chia cho nhiều nhân là hợp lý.

Chữ G trong GPU là graphics, đồ họa. Cái tên ấy vẫn giữ tới giờ, dù việc của GPU đã rộng hơn nhiều.

## Vì sao AI cần GPU?

Một mô hình AI, nhìn từ bên trong, là rất nhiều lớp phép nhân và phép cộng chồng lên nhau. Bạn gõ một câu hỏi, câu đó được đổi thành số rồi chạy qua từng lớp để tính ra chữ tiếp theo. Mỗi chữ trả lời là một lượt tính như vậy.

Từng phép tính rất dễ, chỉ là quá nhiều. Đúng kiểu việc nhặt rau. NVIDIA mô tả GPU có hàng nghìn nhân như những máy tính tay tí hon làm song song để giải phần toán này.

GPU góp mặt ở hai chặng:

- **Huấn luyện**: cho mô hình xem lượng dữ liệu rất lớn và chỉnh dần các con số bên trong. Chặng này nặng nhất, các công ty dùng cả kho máy chủ.
- **Trả lời**: dùng mô hình đã huấn luyện để phục vụ bạn. Nhẹ hơn, nhưng cộng hàng triệu người hỏi lại thì vẫn rất nhiều.

## Dùng ChatGPT, Gemini có cần GPU mạnh không?

Không cần. Khi bạn mở các công cụ này trên web hay điện thoại, phần tính toán nằm ở máy chủ của hãng. Máy bạn chỉ gửi câu hỏi đi và hiện câu trả lời. Laptop văn phòng cũ vẫn dùng được, miễn có mạng.

GPU trong máy chỉ quan trọng khi bạn cho AI chạy ngay trên máy mình: tải mô hình về dùng không cần mạng, tạo ảnh bằng phần mềm cài trong máy, hoặc dùng tính năng AI của ứng dụng dựng video.

Lúc đó con số đáng nhìn nhất là **VRAM**, bộ nhớ riêng của GPU. Trong chuyện nấu cỗ, đó là khoảng sân cho nhóm nhặt rau. Người đông mà sân hẹp, rau không đổ ra hết được thì phải chuyển bớt vào bếp, và chậm hẳn. Ollama, một phần mềm chạy AI tại máy, cũng ghi rõ mô hình có thể nằm trọn trong GPU, nằm một phần, hoặc phải chạy bằng CPU.

Ước lượng nhanh: mô hình 7 tỷ tham số nén ở mức 4 bit chiếm khoảng 3,5 GB, tính từ 7 tỷ nhân nửa byte. Cộng phần dùng lúc chạy thì nên có dư vài GB nữa.

## Xem máy mình có GPU loại nào ở đâu?

1. Mở **Task Manager** (Trình quản lý Tác vụ) bằng tổ hợp **Ctrl + Shift + Esc**.
2. Chọn thẻ **Hiệu suất** (Performance).
3. Tìm dòng **GPU** ở cột trái. Có GPU 0 và GPU 1 thì máy thường có cả loại tích hợp lẫn loại rời.
4. Bấm vào từng dòng, xem tên ở góc trên.

Muốn xem kỹ hơn, nhấn **Windows + R**, gõ `dxdiag`, Enter rồi mở thẻ **Display**. Ở đó có tên card, dung lượng VRAM và phiên bản driver.

**GPU tích hợp** nằm chung với CPU và mượn RAM của máy. Nó lo tốt việc văn phòng, xem phim, game nhẹ. **GPU rời** là con chip riêng có VRAM riêng, khỏe hơn, đổi lại tốn điện và tỏa nóng nhiều hơn.

Laptop mới có thể thêm **NPU**, một con chip lo riêng việc AI. Dòng Copilot+ PC có NPU làm được trên 40 nghìn tỷ phép tính mỗi giây. NPU phục vụ các tính năng AI có sẵn trong Windows và vài ứng dụng, không thay được GPU rời khi chơi game.

## Liên quan gì tới bạn

Người bán hay dùng chữ "máy chạy AI" để thuyết phục bạn lấy cấu hình cao. Hỏi lại một câu: "AI nào, chạy trên máy hay chạy trên mạng?". Rồi đối chiếu:

- Học online, soạn văn bản, chat với AI trên web: GPU tích hợp là đủ. Để tiền cho RAM và ổ SSD.
- Dựng clip bán hàng bằng CapCut, chỉnh ảnh nhiều: GPU rời tầm phổ thông giúp xem trước mượt và xuất nhanh hơn.
- Chơi game nặng, dựng 3D, chạy mô hình AI tại nhà: GPU rời, nhìn VRAM trước rồi mới nhìn tên đời máy.

Mua máy cũ có GPU rời, mở Task Manager ngay tại chỗ xem tên card có khớp lời rao không. Cho chạy thử một game hoặc xuất một đoạn video chừng mười phút, nghe quạt và xem máy có tự tắt không.

## Nguồn

- [NVIDIA – CPU vs GPU? What's the Difference?](https://blogs.nvidia.com/blog/whats-the-difference-between-a-cpu-and-a-gpu/): số nhân và kiểu việc của CPU, GPU.
- [NVIDIA – Why GPUs Are Great for AI](https://blogs.nvidia.com/blog/why-gpus-are-great-for-ai/): mô hình AI gồm nhiều lớp phép tính, GPU xử lý song song.
- [Google Cloud – What is a GPU & Its Importance for AI](https://cloud.google.com/discover/gpu-for-ai): vai trò của GPU khi huấn luyện và khi trả lời.
- [Ollama – FAQ](https://docs.ollama.com/faq): mô hình nằm trong GPU, CPU hoặc chia đôi.
- [HP – How to Check Your PC's Specs](https://www.hp.com/us-en/tech-takes/desktops/explainer/how-to-check-pc-specs-what-they-mean.html): xem GPU bằng Task Manager và dxdiag.
- [Microsoft Learn – Copilot+ PCs developer guide](https://learn.microsoft.com/en-us/windows/ai/npu-devices/): NPU là gì, mức 40 TOPS.
