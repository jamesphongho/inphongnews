---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Tạo ảnh AI trên máy tính: 7 phần mềm mã nguồn mở
duong_dan: tao-anh-ai-tren-may-tinh
tu_khoa: tạo ảnh AI trên máy tính
mo_ta: So 7 phần mềm mã nguồn mở để tạo ảnh AI trên máy tính: giấy phép, bản mới nhất, card đồ họa cần có, tiếng Việt và ảnh có được đem bán hàng.
sapo: Mới tập tạo ảnh AI trên máy tính thì xem InvokeAI, cài bằng nút bấm, giao diện có một phần tiếng Việt. Quen nối khối thì xem ComfyUI, hãng ghi chạy được từ card 4 GB. Ảnh có được đem bán hàng hay không tùy mô hình bạn tải.
ngay_dang: 2027-02-10
dang_luc: 2027-02-10T19:00+07:00
anh_alt: Ảnh bìa bài so phần mềm tạo ảnh AI trên máy tính mã nguồn mở
---
## Tạo ảnh AI trên máy tính: bảng so 7 phần mềm

Phần mềm trong bảng chỉ là cái khung. Cài xong, bạn còn phải tải thêm một mô hình, thứ thật sự vẽ ra ảnh. VRAM là bộ nhớ nằm trên card đồ họa.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Giấy phép phần mềm | Bản mới nhất | Máy cần gì | Giao diện tiếng Việt | Vướng ở đâu |
|---|---|---|---|---|---|
| [InvokeAI](https://invoke.ai) | Apache 2.0 | 7.0.2, 30/12/2026 | Mô hình SDXL: VRAM 8 GB, RAM 16 GB | Có, dịch một phần | Bản CUDA bỏ card GTX 9xx, 10xx |
| [Stability Matrix](https://github.com/LykosAI/StabilityMatrix) | Mã AGPL-3.0; bản cài theo EULA | 2.17.1, 26/12/2026 | Nên có VRAM 12 GB, RAM 16 GB | Không có | Phải cài thêm phần mềm vẽ bên trong |
| [SD.Next](https://github.com/vladmandic/sdnext) | Tệp giấy phép Apache 2.0, README ghi MIT | Nhật ký cập nhật 30/12/2026 | NVIDIA, AMD, Intel hoặc CPU | Có tệp dịch bằng máy | Chưa thấy hãng ghi mức VRAM tối thiểu |
| [Krita AI Diffusion](https://github.com/Acly/krita-ai-diffusion) | GPL-3.0 | 2.1.0, 29/12/2026 | NVIDIA 6 GB VRAM, ổ cứng trống 10 GB | Không có | Phải cài Krita 6.0.1 trở lên trước |
| [ComfyUI](https://comfy.org/) | GPL-3.0 | 0.50.0, 23/12/2026 | VRAM 4 GB, RAM 8 GB | Không có | Phải tập kéo nối từng khối |
| [SwarmUI](https://swarmui.net) | MIT | 0.9.8 Beta, 06/02/2026 | Khuyên card RTX 30xx trở lên | Có, do AI dịch | Bản phát hành cũ nhất bảng |
| [Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic) | AGPL-3.0 | 2.35, 31/12/2026 | Chưa thấy hãng ghi mức VRAM | Không kèm bản dịch nào | Phải gõ lệnh `git` để cài |

## Xếp theo tiêu chí nào

Có bốn điều được đếm: cài bằng nút bấm mà không phải cài phần mềm khác trước; màn hình vẽ kiểu điền ô; hãng ghi mức card cần có; bản mới ra trong tháng 12/2026.

InvokeAI và Stability Matrix đạt cả bốn. SD.Next, Krita AI Diffusion, ComfyUI, SwarmUI mỗi món hụt một điều, tính trên Windows 11. Forge Neo hụt hai điều nên đứng cuối, dù bản mới ra hôm 31/12. Bằng điểm thì món nào cập nhật gần hơn đứng trước.

Thông tin lấy ngày 01/01/2027. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món. Cách xếp này nghiêng về người mới. Người đã quen ComfyUI không có lý do đổi chỉ vì nó đứng thứ năm.

## Từng phần mềm hợp với ai

### InvokeAI

**Hợp với:** người mới, muốn ít phải gõ lệnh.

Bạn tải bộ cài, bấm Install, mở lên rồi chọn mô hình gợi ý. Từ bản 7, phần mềm bắt tạo tài khoản quản trị; hãng giải thích tài khoản này nằm trong máy và không gửi đi đâu. Tệp tiếng Việt có 901 câu, trong khi tiếng Anh khoảng 6.800 câu, nên nhiều nút vẫn là tiếng Anh. Ai đang giữ bản 6 cần sao lưu trước, vì nâng lên rồi thì bản cũ không đọc được dữ liệu. Máy gắn GTX 1060 hay 1080 nên xem món khác.

### Stability Matrix

**Hợp với:** người muốn thử nhiều phần mềm vẽ.

Nó giống một kho ứng dụng: bấm một lần là cài ComfyUI, SwarmUI, InvokeAI, SD.Next hay Forge, và các món đó dùng chung một kho mô hình. Chỗ này đỡ tốn ổ cứng, vì mỗi tệp mô hình thường nặng từ 2 tới 20 GB. Nó cũng có màn vẽ riêng, chạy nhờ ComfyUI cài bên trong. Phần mềm gửi về hãng vài số liệu ẩn danh như hệ điều hành, loại card, gói đã cài; tắt được trong Settings. Chỉ định dùng một món thì cài thẳng món đó cho gọn.

### SD.Next

**Hợp với:** máy dùng card AMD hoặc Intel.

SD.Next nhận card NVIDIA, AMD, Intel Arc, máy Apple Silicon, cả CPU. Trên Windows có bộ cài `.exe` gói sẵn Python và Git, hãng hẹn khoảng 10 tới 30 phút và cần 6 GB ổ cứng, chưa tính mô hình. Kho mã có tệp tiếng Việt dịch bằng máy, nhưng trang hướng dẫn không kể tiếng Việt trong phần ngôn ngữ hỗ trợ. Phần mềm tự chỉnh theo bộ nhớ card, kể cả card 4 GB trở xuống, song hãng không nói mô hình nào cần bao nhiêu. Giấy phép thì hai chỗ ghi hai kiểu, Apache 2.0 và MIT. Cả hai đều cho dùng kinh doanh; muốn sửa mã rồi phát hành lại thì hỏi tác giả trước.

### Krita AI Diffusion

**Hợp với:** người biết vẽ, cần sửa từng vùng.

Đây là phần gắn thêm cho Krita, phần mềm vẽ miễn phí. Bạn khoanh một vùng rồi cho AI vẽ thêm hoặc xóa vật trong vùng đó, ngay trên tranh đang làm. Hãng dặn không dùng Krita tải từ Windows Store hay Steam. Card Intel Arc thì hãng đòi 8 GB. Chạy bằng CPU được nhưng trang cài đặt ghi là rất chậm. Lúc thiết lập, máy hỏi vẽ trên mây hay vẽ tại chỗ. Vẽ trên mây thì mất tiền và ảnh đi ra ngoài. Chỉ cần gõ câu rồi lấy ảnh thì món này thừa.

### ComfyUI

**Hợp với:** người chịu học để làm hàng loạt.

Mỗi bước vẽ là một khối, bạn kéo dây nối lại thành một quy trình rồi lưu để dùng lần sau. Ba món khác trong bảng cũng chạy nhờ nó: SwarmUI, Krita AI Diffusion và màn vẽ của Stability Matrix. Phần lõi không tự tải gì khi bạn chưa yêu cầu. Bộ cài trên máy bàn hỏi bạn có cho gửi thống kê không, hãng ghi không lấy câu lệnh hay ảnh. Cẩn thận với các khối gọi dịch vụ đối tác: chúng tính tiền và gửi dữ liệu đi.

### SwarmUI

**Hợp với:** người định dùng ComfyUI nhưng sợ dây nối.

Mở lên là thẻ Generate với ô nhập câu và nút vẽ. Khi nào quen thì qua thẻ Comfy Workflow, mọi khối nối vẫn nằm đó. Tệp cài cho Windows 11 tự lo phần phụ thuộc, Windows 10 có thể phải cài tay git và .NET 8. Trang chủ viết phần mềm không thu thập dữ liệu của bạn. Tệp tiếng Việt ghi rõ toàn bộ do AI dịch. Gần 11 tháng chưa có bản phát hành mới, và bản đang có vẫn mang chữ Beta.

### Forge Neo

**Hợp với:** người quen giao diện Automatic1111 từ trước.

Forge Neo nối tiếp bản Forge cũ, giữ kiểu màn hình nhiều thẻ quen thuộc và thêm mô hình đời mới. Một người đứng ra giữ dự án và nói thẳng sẽ bỏ qua câu hỏi về card AMD. Cài thì phải dùng `git`, `uv` và Python 3.13, xong mới bấm tệp `webui-user.bat`. Đổi lại, bạn trỏ được tới kho mô hình đang có của Automatic1111 hay ComfyUI, khỏi tải lại. Chưa từng mở cửa sổ dòng lệnh thì đừng bắt đầu ở đây.

Fooocus vẫn được nhiều người tìm, nhưng không xếp vào bảng: trang dự án ghi chỉ còn sửa lỗi, bản 2.5.5 ra ngày 12/08/2024. Trang này cũng cảnh báo có nhiều web giả mang tên Fooocus.

## Ảnh có được đem bán hàng không: xem giấy phép mô hình

Giấy phép ở bảng trên nói về phần mềm. Quyền dùng ảnh phụ thuộc mô hình bạn tải về:

- **Z-Image-Turbo, FLUX.2-klein-4B, FLUX.1-schnell, Qwen-Image (bản đầu):** Apache 2.0, cho dùng vào việc kinh doanh.
- **SDXL:** OpenRAIL++-M, cho kinh doanh nhưng kèm danh sách việc bị cấm.
- **FLUX.1-dev, FLUX.2-klein-9B:** giấy phép phi thương mại của Black Forest Labs. Điều 2d cho dùng ảnh làm ra vào việc kinh doanh, nhưng Điều 2b và 4a cấm chạy mô hình cho mục đích kinh doanh. Trang trợ giúp của hãng ghi cả hai bản đều cần giấy phép thương mại. Shop muốn chắc thì dùng nhóm Apache 2.0 ở trên, hoặc mua giấy phép.
- **Qwen-Image-2.1:** giấy phép Qwen Research, chỉ cho nghiên cứu và đánh giá. Muốn kinh doanh phải xin phép riêng.

Hai tên rất giống nhau như Qwen-Image và Qwen-Image-2.1 lại khác hẳn quyền dùng. Mô hình do cộng đồng trộn lại có thể thêm điều kiện riêng. Trước khi tải, mở trang mô hình và chụp lại dòng License để dành.

## Chọn nhanh theo nhu cầu

- Mới bắt đầu, card RTX 8 GB: InvokeAI với SDXL hoặc Z-Image Turbo bản nén.
- Card chỉ có 4 GB: ComfyUI, mô hình nhẹ như SD 1.5.
- Card NVIDIA: cả bảy món. InvokeAI cần từ GTX 16xx hoặc RTX 20xx, Krita AI Diffusion ghi từ RTX 2060.
- Card AMD hoặc Intel Arc: InvokeAI hay SD.Next. Krita AI Diffusion và ComfyUI cũng ghi có hỗ trợ; Forge Neo thì đừng chọn khi máy gắn card AMD.
- Sửa tranh, sửa ảnh theo vùng: Krita AI Diffusion.
- Chưa biết hợp món nào: Stability Matrix để cài thử rồi gỡ.
- Máy không có card rời: dùng công cụ trên web cho đỡ mất thời gian. Bài [AI tạo ảnh tiếng Việt](/cong-nghe-ai/ai-tao-anh-tieng-viet/) so bản miễn phí của các trang đó, còn bài này chỉ nói phần mềm cài vào máy.

## Liên quan gì tới bạn

Shop làm vài ảnh mỗi tháng thì chưa cần cài gì. Cài vào máy đáng công khi bạn phải ra nhiều ảnh, hoặc mẫu hàng chưa muốn đưa lên web lạ. Không có phí theo lượt, nhưng bạn trả bằng ổ cứng, tiền điện và vài buổi mày mò.

Kiểm máy trước khi tải: nhấn Ctrl + Shift + Esc, qua thẻ Performance, bấm GPU, đọc dòng Dedicated GPU memory. Đó là con số để so với cột "Máy cần gì".

Chữ Việt trên ảnh bán hàng nên gõ sau bằng phần mềm thiết kế. Z-Image chẳng hạn, tài liệu của Krita AI Diffusion chỉ khen hiểu chữ tiếng Trung và tiếng Anh. Câu lệnh cũng nên viết tiếng Anh trước, rồi thử lại bằng tiếng Việt để so.

Ảnh sản phẩm do AI vẽ dễ sai màu, sai đường may. Đặt cạnh món hàng thật mà soát, kẻo khách nhận hàng rồi trả.

## Nguồn

- [InvokeAI – Yêu cầu hệ thống](https://invoke.ai/start-here/system-requirements/): VRAM, RAM, card không hỗ trợ (xem ngày 01/01/2027).
- [InvokeAI – Hỏi đáp](https://invoke.ai/troubleshooting/faq/): tài khoản nằm trong máy (xem ngày 01/01/2027).
- [InvokeAI – Nâng lên bản 7](https://invoke.ai/start-here/upgrading/): dữ liệu bản 6 (xem ngày 01/01/2027).
- [InvokeAI – Kho mã](https://github.com/invoke-ai/InvokeAI): giấy phép, số bản, tệp tiếng Việt (xem ngày 01/01/2027).
- [Stability Matrix – Kho mã](https://github.com/LykosAI/StabilityMatrix): gói cài được, ngôn ngữ, số bản (xem ngày 01/01/2027).
- [Stability Matrix – Tổng quan](https://docs.lykos.ai/stability-matrix/getting-started/overview): máy cần gì, cỡ mô hình (xem ngày 01/01/2027).
- [Lykos – Thỏa thuận người dùng](https://lykos.ai/legal/eula): bản cài sẵn, số liệu gửi đi (xem ngày 01/01/2027).
- [SD.Next – Kho mã](https://github.com/vladmandic/sdnext): hai chỗ ghi giấy phép, phần cứng (xem ngày 01/01/2027).
- [SD.Next – Bộ cài Windows](https://vladmandic.github.io/sdnext-docs/Launcher/): ổ cứng, thời gian cài (xem ngày 01/01/2027).
- [SD.Next – Ngôn ngữ](https://vladmandic.github.io/sdnext-docs/Dev-Locale/): danh sách hỗ trợ, tệp dịch bằng máy (xem ngày 01/01/2027).
- [SD.Next – Offload](https://vladmandic.github.io/sdnext-docs/Offload/): tự chỉnh theo bộ nhớ card (xem ngày 01/01/2027).
- [Krita AI Diffusion – Cài đặt](https://docs.interstice.cloud/installation/): bản Krita, card, ổ cứng (xem ngày 01/01/2027).
- [Krita AI Diffusion – Mô hình nền](https://docs.interstice.cloud/base-models/): chữ tiếng Trung, tiếng Anh của Z-Image (xem ngày 01/01/2027).
- [ComfyUI – Kho mã](https://github.com/Comfy-Org/ComfyUI): giấy phép, mức máy, chạy ngoại tuyến (xem ngày 01/01/2027).
- [Comfy – Quyền riêng tư bản máy bàn](https://comfy.org/privacy/desktop/): thống kê phải đồng ý mới gửi (xem ngày 01/01/2027).
- [SwarmUI – Trang chủ](https://swarmui.net): card khuyên dùng, không thu thập dữ liệu (xem ngày 01/01/2027).
- [SwarmUI – Kho mã](https://github.com/mcmonkeyprojects/SwarmUI): giấy phép, cách cài, số bản (xem ngày 01/01/2027).
- [Forge Neo – Kho mã](https://github.com/Haoming02/sd-webui-forge-classic): giấy phép, cách cài, phần không hỗ trợ (xem ngày 01/01/2027).
- [Fooocus – Kho mã](https://github.com/lllyasviel/Fooocus): tình trạng dự án (xem ngày 01/01/2027).
- [Z-Image-Turbo – Thẻ mô hình](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo): giấy phép (xem ngày 01/01/2027).
- [FLUX.2-klein-4B – Thẻ mô hình](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B): giấy phép (xem ngày 01/01/2027).
- [FLUX.1-schnell – Kho mã FLUX.1](https://github.com/black-forest-labs/flux): giấy phép từng bản (xem ngày 01/01/2027).
- [Black Forest Labs – Giấy phép phi thương mại](https://bfl.ai/legal/non-commercial-license-terms): Điều 2b, 2d, 4a, có nêu FLUX.1 [dev] (xem ngày 01/01/2027).
- [Black Forest Labs – Giấy phép cho bản klein 9B](https://raw.githubusercontent.com/black-forest-labs/flux2/main/model_licenses/LICENSE-FLUX-NON-COMMERICAL): cùng các điều trên (xem ngày 01/01/2027).
- [Black Forest Labs – Trợ giúp về giấy phép](https://help.bfl.ai/articles/9272590838-self-serve-dev-license-overview-pricing): bản nào cần giấy phép thương mại (xem ngày 01/01/2027).
- [SDXL – Thẻ mô hình](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0): giấy phép (xem ngày 01/01/2027).
- [Qwen-Image – Thẻ mô hình](https://huggingface.co/Qwen/Qwen-Image): giấy phép bản đầu (xem ngày 01/01/2027).
- [Qwen-Image-2.1 – Giấy phép](https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE): cấm dùng kinh doanh khi chưa xin phép (xem ngày 01/01/2027).
