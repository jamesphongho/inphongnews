---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Text to speech tiếng Việt offline: giọng nào dùng bán hàng
duong_dan: text-to-speech-tieng-viet-offline
tu_khoa: text to speech tiếng Việt offline
mo_ta: So 7 phần mềm text to speech tiếng Việt offline: giấy phép phần mềm, giấy phép giọng đọc, máy cần gì và món nào được dùng cho video bán hàng.
sapo: Cần text to speech tiếng Việt offline cho video bán hàng thì xem VieNeu-TTS v3 trước: phần mềm và giọng có sẵn đều cho dùng thương mại, chạy được bằng CPU. OmniVoice, ViVoice và MMS của Meta đọc được tiếng Việt nhưng cấm kiếm tiền.
ngay_dang: 2027-02-08
dang_luc: 2027-02-08T07:00+07:00
anh_alt: Ảnh bìa bài so phần mềm text to speech tiếng Việt offline và giấy phép của từng giọng đọc
---
## Text to speech tiếng Việt offline: bảng so giấy phép từng giọng

Phần mềm miễn phí chưa chắc giọng cũng cho bán hàng. Hai thứ này thường nằm ở hai giấy phép riêng, và ba trong bảy món ở bảng này cấm kiếm tiền vì giấy phép của giọng.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Dùng bán hàng được không | Giấy phép phần mềm | Giấy phép mô hình, giọng | Vướng ở đâu | Tiếng Việt |
|---|---|---|---|---|---|
| [VieNeu-TTS v3](https://github.com/pnnbao97/VieNeu-TTS) | Được | Apache-2.0 | Apache-2.0, gồm cả giọng có sẵn | Bản v4 đóng mã, chạy trên máy chủ | Có giọng Bắc, Trung, Nam |
| [VoxCPM2](https://github.com/OpenBMB/VoxCPM) | Được | Apache-2.0 | Apache-2.0 | Khoảng 8 GB bộ nhớ card màn hình | Có, không ghi miền |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Chưa chắc, hai trang của dự án ghi ngược nhau | GPL-3.0 | Mỗi giọng một giấy phép | Phải ghi công, phải xem từng giọng | Có 3 giọng |
| [eSpeak NG](https://github.com/espeak-ng/espeak-ng) | Chưa thấy trang nào cấm | GPL-3.0 | Không có mô hình riêng | Hãng tự nhận giọng kém tự nhiên | Có giọng Bắc, Trung, Nam |
| [OmniVoice](https://github.com/k2-fsa/OmniVoice) | Không | Apache-2.0 | CC BY-NC | Mô hình cấm thương mại | Có, không ghi miền |
| [F5-TTS ViVoice](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice) | Không | MIT | CC BY-NC-SA 4.0 | Chỉ cho nghiên cứu, cần giọng mẫu | Huấn luyện riêng tiếng Việt |
| [MMS-TTS Vietnamese](https://huggingface.co/facebook/mms-tts-vie) | Không | Apache-2.0 (thư viện Transformers) | CC BY-NC 4.0 | Không cập nhật từ 01/09/2023 | Huấn luyện riêng tiếng Việt |

## Xếp theo tiêu chí nào

Tiêu chí duy nhất là giấy phép của giọng có cho bán hàng không, và hãng ghi điều đó rõ tới đâu.

- VieNeu, VoxCPM2: hãng viết thẳng là được dùng thương mại.
- Piper: một trang của dự án xếp giọng vais1000 vào nhóm bán hàng được, trang khác nói Piper chỉ nhắm việc cá nhân và nghiên cứu.
- eSpeak NG: không học từ kho giọng người, nhưng dự án chưa nói riêng về file âm thanh làm ra.
- OmniVoice, ViVoice, MMS: mô hình cấm thương mại. Trong nhóm này, món có lần sửa gần nhất đứng trước.

In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món. Vì vậy bài không nói giọng nào nghe hay hơn. Giấy phép và số bản xem ngày 01/01/2027.

Hai cụm cần nhớ khi đọc bảng: chữ NC trong CC BY-NC là viết tắt của phi thương mại. CC BY không có NC thì bán hàng được, miễn là ghi tên nguồn, dẫn link giấy phép và nói rõ nếu có chỉnh sửa.

## Giọng lấy từ đâu, chủ giọng có đồng ý không

Giấy phép của mô hình là một chuyện, giọng người nằm bên trong là chuyện khác. Bảng này ghi lại điều từng hãng nói về phần đó.

| Tên | Nguồn giọng | Hãng nói gì về quyền |
|---|---|---|
| VieNeu-TTS v3 | Giọng có sẵn, cộng khoảng 10.000 giờ huấn luyện | Chủ giọng có sẵn đã đồng ý, phần huấn luyện không công bố chi tiết |
| VoxCPM2 | Hơn 2 triệu giờ tiếng nói | Trang GitHub không nêu nguồn |
| Piper, vais1000 | Bộ VAIS-1000, nền là Hi-Fi TTS | Cả hai bộ theo CC BY 4.0 |
| eSpeak NG | Công thức, phụ âm có chỗ dùng đoạn ghi sẵn | Không nói riêng |
| OmniVoice | Nhiều bộ, có Emilia | Vì dữ liệu huấn luyện mà mô hình theo CC BY-NC |
| F5-TTS ViVoice | ViVoice và VLSP 2021 tới 2023 | Chỉ cho nghiên cứu |
| MMS-TTS Vietnamese | Thẻ mô hình không ghi | Thẻ mô hình không ghi |

## Máy nào chạy được món nào

| Tên | Bản mới nhất | Máy cần gì | Cách mở |
|---|---|---|---|
| [VieNeu-TTS v3](https://pypi.org/project/vieneu/) | Thư viện 3.9.2, ngày 26/12/2026 | CPU 4 nhân, RAM 4 GB, nên có 8 GB | App Windows, macOS hoặc Python |
| [VoxCPM2](https://github.com/OpenBMB/VoxCPM/releases) | 2.0.3, ngày 11/05/2026 | Card NVIDIA, khoảng 8 GB bộ nhớ | Python, dòng lệnh |
| [Piper](https://pypi.org/project/piper-tts/) | 1.9.3, ngày 28/12/2026 | Windows 64 bit, Python 3.9 trở lên | Python, dòng lệnh |
| [eSpeak NG](https://github.com/espeak-ng/espeak-ng/releases) | 1.52, ngày 12/12/2024 | Windows 8 trở lên | Bộ cài Windows, dòng lệnh |
| [OmniVoice](https://github.com/k2-fsa/OmniVoice/releases) | 0.2.1, ngày 16/07/2026, mã sửa 11/12/2026 | Card NVIDIA, Intel Arc hoặc máy Apple | Python |
| [F5-TTS ViVoice](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice/commits/main) | Kho mô hình sửa ngày 27/11/2026 | Thẻ mô hình không ghi | Python, dòng lệnh |
| [MMS-TTS Vietnamese](https://huggingface.co/facebook/mms-tts-vie) | Bản đầu, ngày 01/09/2023 | Thẻ không ghi, mô hình khoảng 145 MB | Python |

Chạy offline vẫn phải có mạng lần đầu để tải phần mềm và giọng. Sau đó chữ bạn gõ nằm lại trên máy.

## Từng món: được gì, vướng gì

### VieNeu-TTS v3

**Hợp với:** shop cần giọng ba miền, máy không card rời.

Thẻ mô hình có hẳn câu hỏi về chuyện kiếm tiền. Câu trả lời: âm thanh làm từ giọng có sẵn được đưa vào video, sản phẩm, dịch vụ mà không tốn thêm phí. Thẻ cũng nói người cho giọng đã đồng ý. Trang GitHub ghi 25 giọng, thẻ mô hình còn ghi 23, mà lời xác nhận đồng ý nằm ở thẻ này.

Không rành Python thì có app. Bản miễn phí gồm 10 giọng, không hết hạn, âm thanh vẫn được đem bán hàng. Bản Pro giá 690.000 đồng cho một máy Windows, dùng 12 tháng, mở hơn 300 giọng. Hết năm không gia hạn (290.000 đồng) thì app Pro ngừng chạy. Bộ cài chưa ký số nên Windows có thể hiện cảnh báo.

Nhìn kỹ tên giọng trước khi bấm. V3 chạy trên máy bạn. V4 nằm chung app nhưng gửi chữ lên máy chủ và tính tiền theo lượng dùng.

### VoxCPM2

**Hợp với:** người có card NVIDIA, quen dòng lệnh.

Hãng mở cả mã lẫn mô hình và ghi "free for commercial use". Tiếng Việt nằm trong danh sách 30 thứ tiếng, không nói đọc giọng vùng nào.

Bạn tả giọng bằng chữ, máy tự dựng một giọng mới, khỏi cần mẫu giọng của ai. Kết quả mỗi lần một khác, hãng khuyên tạo một tới ba lần. Máy không có card vẫn có đường chạy qua llama.cpp-omni, chỉ là thêm vài bước cài. Giấy phép thoáng nhưng hãng cấm dùng để mạo danh, lừa đảo.

### Piper

**Hợp với:** người quen dòng lệnh, chịu đọc giấy phép.

Ba giọng Việt mang ba giấy phép khác nhau. Giọng vais1000 theo CC BY 4.0. Giọng vivos là CC BY-NC-SA 4.0, cấm kiếm tiền. Giọng 25hours_single ghi giấy phép "Unknown", nghĩa là không rõ, nên tránh.

Riêng vais1000 thì hai trang của cùng dự án nói khác nhau. Trang Commercial use xếp nó vào danh sách giọng mà mọi bộ dữ liệu đều cho dùng thương mại. Trang Voices lại ghi Piper chỉ nhắm việc cá nhân và nghiên cứu, rồi thêm rằng dự án không đặt thêm điều cấm nào. Họ cũng nói mình không cấp quyền cho giọng và khuyên hỏi luật sư nếu làm thương mại. Vì vậy In-Phong không kết luận chắc là được.

Vẫn muốn dùng thì coi ngày tải. Cuối năm 2026 nhiều giọng được huấn luyện lại, bản cũ trùng tên không đạt điều kiện. Mở file MODEL_CARD, thấy chữ hifi_tts_92 mới là bản mới. Khi đăng thì ghi công hai nguồn: VAIS-1000 và Hi-Fi TTS.

### eSpeak NG

**Hợp với:** máy rất cũ, cần thông báo ngắn.

Giọng ở đây chủ yếu do công thức tạo ra, không học từ kho giọng người, nên cả bộ chỉ nặng vài MB. Hãng nói thẳng là nghe rõ nhưng không mượt bằng loại dựa trên bản thu người thật.

Giấy phép GPL-3.0, giống Piper, không cản bạn dùng trên máy mình. Nó ràng buộc khi bạn đưa phần mềm này, hoặc bản sửa từ nó, cho người khác: phải kèm mã nguồn theo cùng giấy phép. Về file âm thanh, văn bản GPL chỉ ràng buộc khi chính nội dung làm ra là tác phẩm thuộc giấy phép. In-Phong chưa thấy dự án viết riêng về chuyện đem file đi quảng cáo. Món này hợp làm chuông báo đơn, đọc số thứ tự hơn là lồng tiếng clip.

### OmniVoice

**Hợp với:** người học, người làm nghiên cứu.

Hơn 600 thứ tiếng, trong đó phần tiếng Việt học từ gần 8.482 giờ tiếng nói. Nhìn số đó dễ ham. Nhưng trang GitHub hiện giấy phép Apache-2.0 là của mã, còn mô hình mang CC BY-NC vì dữ liệu huấn luyện. Muốn biết thì phải mở thẻ mô hình trên Hugging Face. Clip cho shop thì bỏ qua món này.

### F5-TTS ViVoice

**Hợp với:** sinh viên làm đề tài tiếng nói.

Mô hình học từ 1.000 giờ tiếng Việt, tác giả tự bỏ tiền và dùng máy riêng để huấn luyện. Thẻ ghi chỉ cho nghiên cứu, không thương mại. Phần mềm F5-TTS đi kèm lại theo MIT, rất thoáng, nhưng mô hình gốc của F5-TTS cũng là CC BY-NC. Ai chỉ đọc giấy phép của phần mềm sẽ tưởng cả bộ được đem bán hàng.

Món này không có giọng sẵn. Nó cần một đoạn thu mẫu mới đọc được, và thẻ cấm nhân bản giọng của ai chưa đồng ý hợp pháp. Bài này không chỉ cách làm phần đó.

### MMS-TTS Vietnamese

**Hợp với:** người tập viết code với giọng nói.

Meta thả ra từ tháng 9/2023 rồi để nguyên. Mô hình chỉ khoảng 36 triệu tham số, trong khi VoxCPM2 tới 2 tỷ. Gọi bằng thư viện Transformers từ bản 4.33. CC BY-NC 4.0 cấm thương mại, nên chỉ để học và thử.

## Chọn nhanh theo nhu cầu

- Làm clip bán hàng, máy thường, ngại Python: app VieNeu, chọn giọng V3.
- Có card NVIDIA, muốn một giọng không giống ai: VoxCPM2.
- Cần máy đọc hàng trăm câu bằng dòng lệnh, dùng trong nhà: Piper. Đem bán hàng thì hỏi người rành luật trước.
- Đọc số thứ tự, báo đơn trên máy cũ: eSpeak NG.
- Học, nghiên cứu, không đăng kiếm tiền: OmniVoice, ViVoice, MMS.
- Không muốn cài gì: xem bài [giọng đọc AI tiếng Việt trên web](/cong-nghe-ai/giong-doc-ai-tieng-viet/). Bài đó đếm số chữ miễn phí của các trang, còn ở đây là phần mềm nằm trong máy bạn.

## Liên quan gì tới bạn

Shop hay có lời chưa muốn lộ: giá sắp giảm, tên mẫu mới, kịch bản mùa sale. Đọc ngay trên máy thì chữ không phải gửi cho trang nào. Bù lại bạn tự lo cài đặt, và máy yếu thì chờ lâu hơn.

Trước khi chọn giọng, lấy một câu thật của shop cho nó đọc: "Áo thun cổ tròn size L, giá 129k, còn 12 cái". Nghe coi số, chữ viết tắt và dấu hỏi ngã có trật không.

Giọng của người khác thì phải xin phép chủ giọng trước, kể cả nhân viên hay người nhà. Nhận lời bằng tin nhắn hoặc giấy để còn giữ lại. Ai rút lại lời đồng ý thì ngừng dùng giọng đó.

Đăng lên TikTok thì bật mục "Nội dung do AI tạo" trước khi bấm đăng, vì nền tảng này buộc khai báo âm thanh AI nghe như thật. Luật Trí tuệ nhân tạo của Việt Nam có hiệu lực từ 1/3/2026 cũng yêu cầu gắn nhãn khi giả lập giọng nói người thật.

Cuối cùng, tạo một file ghi chú: tên phần mềm, số bản, tên giọng, ngày tải, kèm bản chụp trang giấy phép. Giấy phép đổi được. Bản chụp cho thấy hôm bạn tải nó ghi gì.

## Nguồn

- [VieNeu-TTS – Trang GitHub](https://github.com/pnnbao97/VieNeu-TTS): giấy phép mã, 25 giọng, V3 trên máy và V4 trên máy chủ (xem ngày 01/01/2027).
- [VieNeu-TTS v3 Turbo – Thẻ mô hình](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo): quyền thương mại, sự đồng ý của người cho giọng (xem ngày 01/01/2027).
- [PyPI – vieneu](https://pypi.org/project/vieneu/): số bản, ngày phát hành (xem ngày 01/01/2027).
- [VieNeu – Ứng dụng trên máy](https://www.vieneu.io/#/download): cấu hình, V3 và V4 trong app, bộ cài chưa ký số (xem ngày 01/01/2027).
- [VieNeu – Chính sách giá](https://www.vieneu.io/#/legal/chinh-sach-gia): giá bản Pro, giá gia hạn (xem ngày 01/01/2027).
- [VieNeu – Điều khoản dịch vụ](https://www.vieneu.io/#/legal/dieu-khoan-dich-vu): khoản 3.6, âm thanh làm ra được dùng thương mại (xem ngày 01/01/2027).
- [VieNeu – Bảng giá, mục Bản quyền app máy tính](https://www.vieneu.io/#/pricing): 10 giọng ở bản miễn phí, hơn 300 giọng V3 ở bản Pro, hết hạn thì app ngừng chạy (xem ngày 01/01/2027).
- [VoxCPM – Trang GitHub](https://github.com/OpenBMB/VoxCPM): giấy phép, 30 thứ tiếng, yêu cầu máy, điều cấm (xem ngày 01/01/2027).
- [VoxCPM – Releases](https://github.com/OpenBMB/VoxCPM/releases): bản 2.0.3 (xem ngày 01/01/2027).
- [Piper – Trang GitHub](https://github.com/OHF-Voice/piper1-gpl): giấy phép, cách cài (xem ngày 01/01/2027).
- [PyPI – piper-tts](https://pypi.org/project/piper-tts/): số bản, ngày, hệ máy (xem ngày 01/01/2027).
- [Piper – Commercial use](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md): danh sách giọng có dữ liệu cho dùng thương mại, bản cũ không đạt (xem ngày 01/01/2027).
- [Piper – Voice licensing](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md): dự án không cấp quyền cho giọng, khuyên hỏi luật sư (xem ngày 01/01/2027).
- [Piper – Voices](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): mục đích cá nhân và nghiên cứu (xem ngày 01/01/2027).
- [Piper – Thẻ giọng vais1000](https://huggingface.co/rhasspy/piper-voices/raw/main/vi/vi_VN/vais1000/medium/MODEL_CARD): CC BY 4.0, gốc hifi_tts_92 (xem ngày 01/01/2027).
- [Piper – Thẻ giọng vivos](https://huggingface.co/rhasspy/piper-voices/raw/main/vi/vi_VN/vivos/x_low/MODEL_CARD): CC BY-NC-SA 4.0 (xem ngày 01/01/2027).
- [Piper – Thẻ giọng 25hours_single](https://huggingface.co/rhasspy/piper-voices/raw/main/vi/vi_VN/25hours_single/low/MODEL_CARD): giấy phép không rõ (xem ngày 01/01/2027).
- [eSpeak NG – Trang GitHub](https://github.com/espeak-ng/espeak-ng): cách tạo tiếng, hệ máy (xem ngày 01/01/2027).
- [eSpeak NG – Languages](https://github.com/espeak-ng/espeak-ng/blob/master/docs/languages.md): ba giọng Việt (xem ngày 01/01/2027).
- [eSpeak NG – Phoneme tables](https://github.com/espeak-ng/espeak-ng/blob/master/docs/phontab.md): phụ âm dùng đoạn ghi sẵn (xem ngày 01/01/2027).
- [eSpeak NG – COPYING](https://github.com/espeak-ng/espeak-ng/blob/HEAD/COPYING): GPL-3.0 và phần nói về kết quả làm ra (xem ngày 01/01/2027).
- [OmniVoice – Trang GitHub](https://github.com/k2-fsa/OmniVoice): giấy phép mã, loại máy (xem ngày 01/01/2027).
- [OmniVoice – Thẻ mô hình](https://huggingface.co/k2-fsa/OmniVoice): mô hình CC BY-NC (xem ngày 01/01/2027).
- [OmniVoice – Languages](https://github.com/k2-fsa/OmniVoice/blob/master/docs/languages.md): số giờ tiếng Việt (xem ngày 01/01/2027).
- [F5-TTS Vietnamese ViVoice – Thẻ mô hình](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice): giấy phép, 1.000 giờ, điều cấm (xem ngày 01/01/2027).
- [F5-TTS – Trang GitHub](https://github.com/SWivid/F5-TTS): mã theo MIT, mô hình gốc theo CC BY-NC (xem ngày 01/01/2027).
- [MMS-TTS Vietnamese – Thẻ mô hình](https://huggingface.co/facebook/mms-tts-vie): giấy phép, cỡ mô hình, ngày (xem ngày 01/01/2027).
- [Hugging Face Transformers – Trang GitHub](https://github.com/huggingface/transformers): giấy phép thư viện (xem ngày 01/01/2027).
- [Creative Commons – BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en): cách ghi công (xem ngày 01/01/2027).
- [Creative Commons – BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en): nghĩa của NC (xem ngày 01/01/2027).
- [TikTok – Nội dung do AI tạo](https://www.tiktok.com/tns-inapp/pages/ai-generated-content?lang=vi-VN): khi nào phải khai báo (xem ngày 01/01/2027).
- [Bộ Khoa học và Công nghệ – Luật Trí tuệ nhân tạo](https://mst.gov.vn/quoc-hoi-lan-dau-thong-qua-luat-tri-tue-nhan-tao-yeu-cau-gan-nhan-cac-san-pham-ai-197251213154644789.htm): gắn nhãn giọng giả lập (xem ngày 01/01/2027).
- [Cổng thông tin Chính phủ – Dấu hiệu nhận biết nội dung AI](https://media.chinhphu.vn/noi-dung-do-ai-tao-ra-phai-co-dau-hieu-nhan-biet-102260227152118678.htm): ngày luật có hiệu lực (xem ngày 01/01/2027).
