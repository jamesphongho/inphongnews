---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: Nhận dạng giọng nói tiếng Việt: 9 bộ tự cài trên máy
duong_dan: nhan-dang-giong-noi-tieng-viet
tu_khoa: nhận dạng giọng nói tiếng Việt
mo_ta: So 9 bộ nhận dạng giọng nói tiếng Việt tự cài trên máy: giấy phép mã và mô hình, máy cần gì, bộ nào không phải mã nguồn mở đúng nghĩa.
sapo: PhoWhisper là bộ nhận dạng giọng nói tiếng Việt nên xem đầu tiên nếu bạn có người biết Python. Máy yếu, không mạng thì xem Vosk. Cả 9 bộ cho kinh doanh, nhưng Parakeet và ChunkFormer không phải mã nguồn mở đúng nghĩa.
ngay_dang: 2027-02-07
dang_luc: 2027-02-07T12:00+07:00
anh_alt: Ảnh bìa bài so 9 bộ nhận dạng giọng nói tiếng Việt tự cài trên máy
---
## Nhận dạng giọng nói tiếng Việt: bảng so 9 bộ

Chín bộ này đều có tiếng Việt, cài trên máy của bạn và dành cho người biết gõ lệnh. Bảy bộ đầu theo giấy phép mã nguồn mở, hai bộ cuối thì không hẳn. Cần thứ mở lên là dùng cho cuộc họp thì xem [bài AI ghi biên bản họp](/cong-nghe-ai/ai-ghi-bien-ban-hop/); công cụ gỡ băng tệp ghi âm trên mạng là chuyện khác, bài này không xét.

**Thông tin được tổng hợp mới nhất tại thời điểm 01/01/2027.** Giá, gói miễn phí và tính năng do hãng công bố, có thể đổi sau ngày này. Xem lại trang chính hãng trước khi đăng ký hoặc trả tiền.

| Tên | Giấy phép phần mềm | Giấy phép mô hình | Bản mới nhất | Máy chạy | Vướng ở đâu |
|---|---|---|---|---|---|
| [Whisper](https://github.com/openai/whisper) | MIT | MIT | 26/06/2025 | Python, bộ nhớ card 1 đến 10 GB | Có lúc tự thêm câu không ai nói |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | MIT | 1.2.1, ngày 31/10/2025 | CPU hoặc card NVIDIA | Card NVIDIA phải có CUDA 12, cuDNN 9 |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | MIT | 1.9.6, ngày 23/11/2026 | CPU đủ chạy, RAM 273 MB tới 3,9 GB | Phải tự biên dịch, dùng bằng dòng lệnh |
| [PhoWhisper](https://github.com/VinAIResearch/PhoWhisper) | BSD-3-Clause | BSD-3-Clause | Sửa cuối 12/11/2024 | Python, chưa thấy ghi cấu hình | Tải phải đăng nhập, chia sẻ thông tin tài khoản |
| [Cohere Transcribe 2](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) | Apache-2.0 (Transformers) | Apache-2.0 | 14/12/2026 | Python 3.11, chưa thấy ghi cấu hình | Không có chế độ nghe trực tiếp, không tách người nói |
| [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR) | Apache-2.0 | Apache-2.0 | Sửa cuối 26/06/2026 | Ví dụ của hãng chạy card NVIDIA | Mốc thời gian chưa có tiếng Việt |
| [Vosk](https://github.com/alphacep/vosk-api) | Apache-2.0 | Apache-2.0 | 0.3.50, ngày 22/04/2024 | Raspberry Pi, điện thoại, máy tính | Tỷ lệ sai hãng ghi 15,70% |
| [ChunkFormer RNNT Large Vie](https://huggingface.co/khanhld/chunkformer-rnnt-large-vie) | CC BY 4.0 | CC BY 4.0 | 1.2.2, ngày 14/11/2025 | Python, ví dụ chạy card NVIDIA | Bản CTC cùng nhà cấm kinh doanh |
| [Parakeet CTC Vietnamese](https://huggingface.co/nvidia/parakeet-ctc-0.6b-Vietnamese) | Apache-2.0 (NeMo) | NVIDIA Open Model License | Sửa cuối 07/02/2026 | Linux, card NVIDIA | NVIDIA được sửa giấy phép về sau |

Phần mềm và mô hình đều tải miễn phí. Chi phí của bạn là máy chạy và công người cài.

## Xếp theo tiêu chí nào

Bảng xếp theo mức dễ dùng của giấy phép khi đem đi bán hàng. Bảy bộ đầu dùng giấy phép mở phổ biến cho cả hai phần; bốn bộ họ Whisper đặt cạnh nhau, ba bộ còn lại theo chữ cái. Hai bộ cuối vẫn cho kinh doanh, nhưng không phải mã nguồn mở đúng nghĩa. ChunkFormer dùng CC BY 4.0, giấy phép viết cho nội dung, không nằm trong nhóm được tổ chức OSI duyệt. Mô hình Parakeet theo thỏa thuận riêng của NVIDIA, dù phần mềm chạy nó là mã mở. Thứ tự này không nói bộ nào nghe đúng hơn.

Ngày xem: 01/01/2027. In-Phong xếp theo thông tin hãng công bố, chưa dùng thử từng món, cũng chưa chạy mô hình nào trên máy.

## Họ Whisper và năm bộ khác

### Whisper

**Hợp với:** người muốn bắt đầu từ bản gốc.

OpenAI viết rõ cả mã lẫn mô hình theo MIT, nên đưa vào sản phẩm bán được, chỉ cần giữ thông báo bản quyền. Trang Hugging Face của bản large-v3 lại ghi Apache-2.0; hai giấy phép đều cho kinh doanh. Có sáu cỡ. Cỡ nhỏ nhất cần khoảng 1 GB bộ nhớ card, cỡ lớn khoảng 10 GB, bản turbo khoảng 6 GB. Hãng cảnh báo máy có thể viết ra chữ không hề có trong âm thanh, hoặc lặp đi lặp lại một câu, và dễ sai hơn ở ngôn ngữ ít dữ liệu. Biên bản họp quan trọng thì phải có người nghe lại.

### faster-whisper

**Hợp với:** ai đã chọn Whisper nhưng thấy chậm.

Vẫn mô hình Whisper, đổi bộ máy chạy bên dưới. SYSTRAN ghi nhanh tới 4 lần so với bản gốc ở cùng độ chính xác, tốn ít bộ nhớ hơn. Trong bảng đo của họ, 13 phút âm thanh chạy bằng bản large-v2 nén 8-bit trên card RTX 3070 Ti hết 59 giây, chiếm gần 3 GB. Khỏi cài FFmpeg, có sẵn phần bỏ đoạn im lặng. Không có card NVIDIA thì vẫn chạy bằng CPU. Nó là thư viện Python, không có cửa sổ để bấm, nên người không viết mã sẽ bí ngay bước đầu.

### whisper.cpp

**Hợp với:** lập trình viên muốn gắn vào ứng dụng nhẹ.

Viết bằng C/C++, không cần Python. Hãng liệt kê Windows, Mac, Linux, Android, iOS, cả Raspberry Pi. Cỡ nhỏ nhất ăn khoảng 273 MB RAM, cỡ large khoảng 3,9 GB. Theo hướng dẫn thì bạn tự biên dịch mã nguồn. Về tệp ghi âm, hai trang của hãng ghi lệch nhau: trang chính bảo lệnh mẫu chỉ nhận WAV 16-bit, trang của chính lệnh đó ghi nhận cả mp3, flac, ogg. Đổi sang WAV trước cho chắc. Có một chỗ dễ tải nhầm: tên mô hình có đuôi ".en" chỉ biết tiếng Anh. Muốn nghe tiếng Việt phải lấy bản không đuôi.

### PhoWhisper

**Hợp với:** việc chỉ cần tiếng Việt, nhiều giọng vùng miền.

VinAI lấy Whisper rồi dạy thêm bằng 844 giờ tiếng Việt. Trên bộ thử VIVOS, VinAI ghi tỷ lệ sai 4,67% ở bản lớn, 10,41% ở bản nhỏ nhất. BSD-3-Clause cho bán hàng, miễn giữ thông báo bản quyền và không lấy tên VinAI ra quảng cáo. Mô hình để trên Hugging Face, muốn tải phải có tài khoản và đồng ý chia sẻ thông tin tài khoản với tác giả. Kho mã đứng yên từ tháng 11/2024. Ai cần hãng sửa lỗi đều đặn thì nên tránh.

### Cohere Transcribe 2

**Hợp với:** nhóm cần mốc thời gian cho từng từ.

Mô hình 2 tỷ tham số, biết 14 thứ tiếng, ra tháng 12/2026. Bạn chọn được hai kiểu chữ: giữ nguyên tiếng ậm ừ, hoặc dọn sạch. Cohere đo tiếng Việt trên bộ FLEURS, tỷ lệ sai 3,05%; bản Nano nhỏ hơn là 5,54%. Mốc thời gian thì hãng mới kiểm ở tiếng Anh, Pháp và Hà Lan, tiếng Việt phải tự dò lại. Họp nhiều người mà muốn biết ai nói câu nào thì bộ này không làm, hãng khuyên ghép thêm một mô hình khác.

### Qwen3-ASR

**Hợp với:** hệ thống phải nghe nhiều thứ tiếng.

Alibaba đưa ra hai cỡ, 0,6 và 1,7 tỷ tham số, nghe 30 ngôn ngữ trong đó có tiếng Việt. Cả hai nhận được âm thanh trực tiếp lẫn tệp có sẵn. Bộ căn mốc thời gian đi kèm chỉ hỗ trợ 11 ngôn ngữ và thiếu tiếng Việt, nên làm phụ đề sẽ kẹt ở bước này. Alibaba còn có dịch vụ gọi qua mạng cùng tên; muốn âm thanh ở lại máy thì đừng dùng đường đó. Người chỉ có máy văn phòng, không card rời, nên xem bộ khác.

### Vosk

**Hợp với:** thiết bị nhỏ, nơi không có mạng.

Mô hình tiếng Việt nhỏ chỉ nặng 32 MB, bản lớn hơn 78 MB. Hãng ghi chạy không cần mạng trên Raspberry Pi, Android, iOS và máy tính, trả chữ ngay khi đang nói. Bù lại, hãng ghi tỷ lệ sai 15,70% trên VIVOS, tức cứ 100 từ sai gần 16. Dùng cho vài khẩu lệnh ngắn thì được, gỡ cả buổi phỏng vấn thì bạn sẽ ngồi sửa rất lâu. Bản đánh số mới nhất đã hơn hai năm, dù mã nguồn vẫn có người sửa trong tháng 12/2026.

### ChunkFormer RNNT Large Vie

**Hợp với:** bản ghi dài nhiều giờ, chỉ tiếng Việt.

Nhóm của Khanh Le dạy mô hình bằng khoảng 5.000 giờ tiếng Việt và ghi xử lý được bản ghi dài tới 16 tiếng. Bảng của tác giả ghi card 80 GB nhận 980 phút một lượt, card 24 GB nhận 240 phút. Tỷ lệ sai tự công bố trên VIVOS là 2,49%. Giấy phép CC BY 4.0 cho kinh doanh, kèm điều kiện ghi tên tác giả, dẫn link giấy phép và nói rõ nếu có sửa. Cẩn thận lúc chép lệnh: ví dụ ở trang mã nguồn trỏ sẵn tới bản CTC, mà bản CTC mang giấy phép CC BY-NC, cấm dùng thương mại. Phải sửa tên mô hình thành bản RNNT.

### Parakeet CTC Vietnamese

**Hợp với:** đội có máy Linux và card NVIDIA.

NVIDIA dạy bộ này bằng hơn 2.000 giờ tiếng Việt, nghe được câu chen tiếng Anh, tự thêm dấu câu và viết hoa. Tỷ lệ sai hãng tự đo trên VIVOS là 5,96%. Trang mô hình ghi dùng kinh doanh được. Thỏa thuận đi kèm là văn bản riêng của NVIDIA: đưa mô hình cho người khác thì phải gửi kèm thỏa thuận và dòng ghi nguồn; đi kiện vì cho rằng mô hình vi phạm bản quyền hay bằng sáng chế thì mất quyền dùng; hãng sửa thỏa thuận mà bạn không theo thì phải ngừng. Hệ điều hành hãng hỗ trợ chỉ ghi Linux. Cửa hàng toàn máy Windows nên bỏ qua.

## Đọc các con số tỷ lệ sai thế nào

Tỷ lệ sai từ, viết tắt WER, đếm số từ bị sai, thiếu hoặc thừa trên 100 từ. Các con số ở trên do từng hãng tự đo, mỗi nơi dọn chữ một kiểu trước khi chấm, nên đặt cạnh nhau để tham khảo thôi. Cohere đo trên FLEURS; PhoWhisper, Vosk, ChunkFormer, Parakeet đo trên VIVOS, nên càng không so thẳng được. VIVOS là câu đọc từng câu một, thu ở chỗ yên tĩnh bằng micro tốt. Tiếng xe ngoài quán hay hai người nói chồng nhau thì khác hẳn.

Trang của Qwen3-ASR gộp tiếng Việt vào điểm trung bình nhiều thứ tiếng. Số riêng nằm ở bảng FLEURS do Cohere tự chạy: Qwen3-ASR 1.7B sai 5,57%, Whisper large-v3 sai 8,17%. Nhớ rằng đó là số do đối thủ đo.

## Mô hình cấm đem đi kinh doanh

Ba mô hình tiếng Việt hay gặp trên Hugging Face có chữ NC trong giấy phép, nghĩa là cấm dùng thương mại: ChunkFormer CTC Large Vie, wav2vec2-base-vietnamese-250h và Zipformer-30M-RNNT-6000h. Làm đồ án thì được, gắn vào ứng dụng bán hàng hay tổng đài của công ty thì không.

## Chọn nhanh theo nhu cầu

- Chỉ tiếng Việt, đội có người viết Python: thử PhoWhisper, rồi so với ChunkFormer bản RNNT.
- Máy văn phòng không có card rời: whisper.cpp hoặc faster-whisper, bắt đầu từ cỡ small.
- Thiết bị nhỏ, không có mạng, ra lệnh ngắn: Vosk.
- Cuộc gọi chen tiếng Anh, có máy chủ Linux: Parakeet, bộ này cũng trả mốc từng từ.
- Phụ đề cần mốc từng từ mà không có máy Linux: Cohere Transcribe 2, nhớ dò lại mốc tiếng Việt.
- Cần chiều ngược lại, từ chữ ra giọng: xem bài [giọng đọc AI tiếng Việt](/cong-nghe-ai/giong-doc-ai-tieng-viet/).

## Liên quan gì tới bạn

Phòng khám, văn phòng luật, trung tâm dạy thêm thường ngại đưa bản ghi của khách lên mạng. Tải mô hình về rồi chạy tại chỗ thì tệp ghi âm nằm trong máy bạn, mạng chỉ cần lúc tải. Muốn chắc, rút dây mạng rồi chạy một tệp.

Cách chọn đỡ tốn công là lấy chính tiếng của khách mình làm đề thi. Chọn 10 phút ghi âm thật, có giọng miền Trung, có tiếng ồn, có tên thuốc hay tên món hàng bạn bán. Gõ tay bản đúng. Cho hai bộ chạy cùng đoạn đó rồi đếm từ sai. Sai chữ "không" trong một câu dặn liều thuốc nguy hiểm hơn sai năm chữ "ờ", nên xem cả loại lỗi.

Ghi âm khách thì báo trước và xin họ đồng ý. Đặt luôn ngày xóa tệp gốc. Chụp lại trang giấy phép hôm tải mô hình, lỡ sau này hãng đổi điều khoản thì còn cái để đối chiếu.

## Nguồn

- [OpenAI – Whisper](https://github.com/openai/whisper): giấy phép MIT cho mã và mô hình, các cỡ, bộ nhớ card (xem ngày 01/01/2027).
- [OpenAI – Danh sách ngôn ngữ của Whisper](https://github.com/openai/whisper/blob/main/whisper/tokenizer.py): có tiếng Việt.
- [OpenAI – Thẻ mô hình large-v3](https://huggingface.co/openai/whisper-large-v3): Apache-2.0, cảnh báo viết thêm chữ và lặp câu.
- [OpenAI – Whisper Releases](https://github.com/openai/whisper/releases): bản 20250625.
- [SYSTRAN – faster-whisper](https://github.com/SYSTRAN/faster-whisper): tốc độ, cách cài, yêu cầu card (xem ngày 01/01/2027).
- [SYSTRAN – Mô hình large-v3 đã đổi](https://huggingface.co/Systran/faster-whisper-large-v3): giấy phép MIT.
- [SYSTRAN – Releases](https://github.com/SYSTRAN/faster-whisper/releases): bản 1.2.1.
- [ggml-org – whisper.cpp](https://github.com/ggml-org/whisper.cpp): hệ điều hành, RAM, tệp WAV 16-bit (xem ngày 01/01/2027).
- [ggml-org – Lệnh whisper-cli](https://github.com/ggml-org/whisper.cpp/blob/HEAD/examples/cli/README.md): các loại tệp âm thanh nhận được.
- [ggml-org – Mô hình đã đổi](https://huggingface.co/ggerganov/whisper.cpp): giấy phép MIT.
- [ggml-org – Releases](https://github.com/ggml-org/whisper.cpp/releases): bản 1.9.6.
- [VinAI – PhoWhisper](https://github.com/VinAIResearch/PhoWhisper): 844 giờ, tỷ lệ sai, BSD-3-Clause (xem ngày 01/01/2027).
- [VinAI – PhoWhisper-large](https://huggingface.co/vinai/PhoWhisper-large): giấy phép mô hình, phải đăng nhập mới tải.
- [Cohere – Transcribe 2](https://huggingface.co/CohereLabs/cohere-transcribe-2.0): Apache-2.0, 14 ngôn ngữ, bảng FLEURS tiếng Việt, các giới hạn (xem ngày 01/01/2027).
- [Hugging Face – Giấy phép Transformers](https://github.com/huggingface/transformers/blob/main/LICENSE): Apache-2.0.
- [Alibaba – Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR): ngôn ngữ, hai cỡ, bộ căn mốc thời gian (xem ngày 01/01/2027).
- [Alibaba – Qwen3-ASR-1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B): giấy phép mô hình.
- [Alpha Cephei – Vosk Models](https://alphacephei.com/vosk/models): hai mô hình tiếng Việt, dung lượng, tỷ lệ sai (xem ngày 01/01/2027).
- [Alpha Cephei – Vosk](https://alphacephei.com/vosk/): chạy không cần mạng, thiết bị hỗ trợ.
- [Alpha Cephei – Kho mã Vosk](https://github.com/alphacep/vosk-api): Apache-2.0, bản 0.3.50.
- [ChunkFormer – Kho mã](https://github.com/khanld/chunkformer): giấy phép phần mềm, bản ghi 16 giờ, mức theo card, ví dụ trỏ bản CTC (xem ngày 01/01/2027).
- [ChunkFormer – RNNT Large Vie](https://huggingface.co/khanhld/chunkformer-rnnt-large-vie): CC BY 4.0, 5.000 giờ, tỷ lệ sai.
- [ChunkFormer – CTC Large Vie](https://huggingface.co/khanhld/chunkformer-ctc-large-vie): CC BY-NC 4.0.
- [Creative Commons – CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en): cho kinh doanh, phải ghi nguồn.
- [SPDX – Danh sách giấy phép](https://spdx.org/licenses/): CC BY 4.0 không có dấu OSI duyệt.
- [Creative Commons – CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en): cấm dùng thương mại.
- [NVIDIA – Parakeet CTC Vietnamese](https://huggingface.co/nvidia/parakeet-ctc-0.6b-Vietnamese): dữ liệu dạy, tỷ lệ sai, hệ điều hành, được kinh doanh (xem ngày 01/01/2027).
- [NVIDIA – Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/): điều kiện khi đưa mô hình cho người khác, khi kiện, khi hãng sửa thỏa thuận.
- [VIVOS](https://huggingface.co/datasets/AILAB-VNUHCM/vivos): cách thu bộ thử tiếng Việt.
- [NVIDIA – Kho mã NeMo](https://github.com/NVIDIA-NeMo/Speech): Apache-2.0.
- [wav2vec2-base-vietnamese-250h](https://huggingface.co/nguyenvulebinh/wav2vec2-base-vietnamese-250h): CC BY-NC 4.0.
- [Zipformer-30M-RNNT-6000h](https://huggingface.co/hynt/Zipformer-30M-RNNT-6000h): CC BY-NC-ND 4.0.
