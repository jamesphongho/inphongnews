---
loai: bai
chuyen_muc: cong-nghe-ai
tieu_de: API là gì? Giải thích dễ hiểu cho người không học code
duong_dan: api-la-gi
tu_khoa: API là gì
mo_ta: API là gì, giải thích cho người không học code qua chuyện quầy một cửa, quét mã QR chuyển khoản, tra đơn hàng. Kèm cách giữ khóa API khỏi lộ.
sapo: API là gì? Là chỗ một phần mềm nhận yêu cầu của phần mềm khác theo mẫu định sẵn rồi trả kết quả. Nhờ vậy trang bán hàng hiện được tình trạng đơn lấy từ hãng vận chuyển.
ngay_dang: 2027-01-31
dang_luc: 2027-01-31T19:00+07:00
anh_alt: Ảnh bìa bài giải thích API là gì
---
## API là gì, nói cho người không học code?

Bạn ra phường làm giấy tờ. Bạn không được vào phòng lưu trữ tự lục hồ sơ. Bạn tới quầy một cửa, điền đúng tờ mẫu, nộp vào. Cán bộ kiểm tra, đi lấy bên trong, rồi trả kết quả qua ô cửa. Điền thiếu thì tờ đơn bị trả lại.

API là cái quầy ấy, chỉ khác là người đứng xếp hàng cũng là phần mềm. Nó viết tắt của Application Programming Interface, giao diện lập trình ứng dụng. Mỗi API quy định ba thứ:

- **Nhận yêu cầu gì:** ví dụ tra đơn hàng, tính phí giao.
- **Điền mẫu thế nào:** cần mã đơn, cần cân nặng, viết theo kiểu nào.
- **Trả về cái gì:** tình trạng đơn, số tiền, hoặc báo lỗi.

Phần mềm bên ngoài chỉ biết ô cửa. Bên trong tổ chức ra sao, dữ liệu của người khác nằm đâu, nó không thấy.

## Khác gì trang web hay ứng dụng mình bấm hằng ngày?

Trang web có nút, có hình, làm cho mắt người. API trả về chữ và số trơ trọi, làm cho máy đọc. Cùng một đơn hàng:

| | Bạn mở trang theo dõi đơn | Phần mềm hỏi qua API |
|---|---|---|
| Hỏi bằng | Gõ mã vào ô, bấm nút | Gửi một dòng yêu cầu có mã đơn |
| Nhận được | Trang có màu, có bản đồ | Một mẩu dữ liệu như `{"Status":"delivering"}` |
| 500 đơn thì | Gõ 500 lần | Máy tự hỏi, hết 500 đơn |

Dòng thứ ba là lý do API có mặt khắp nơi.

## Gặp API ở đâu trong đời thường?

### Tra đơn hàng ngay trong trang của shop

Shop trên mạng không có xe, không có bưu tá. Nhưng bạn vào trang của shop vẫn thấy "đang giao". Trang đó lấy thông tin từ hãng vận chuyển qua API.

Giao Hàng Nhanh có trang công khai dành cho người làm phần mềm, liệt kê các ô cửa của họ: tạo đơn, tính phí, ước ngày giao, theo dõi đơn. Mỗi ô cửa có tờ mẫu riêng.

Hãng còn có chiều ngược lại gọi là **webhook**. Thay vì shop cứ vài phút hỏi một lần, shop để lại địa chỉ nhận, đơn đổi trạng thái là hãng tự báo sang. Giống như để lại số điện thoại ở quầy, có kết quả thì người ta gọi.

### Quét mã QR trả tiền bát phở

Bạn quét mã, tên chủ quán hiện ra, bấm chuyển, bên kia báo nhận được tiền. Ngân hàng của bạn và của chủ quán có thể là hai nơi khác nhau mà vẫn hiểu nhau. Chia ra cho dễ thấy:

1. Mã VietQR là **tờ mẫu điền sẵn**: trong đó có ngân hàng nào, số tài khoản nào, có khi cả số tiền. Nhờ theo chung một chuẩn nên ứng dụng ngân hàng nào trong mạng lưới cũng đọc được.
2. Ứng dụng đọc mã, gửi yêu cầu về ngân hàng của bạn để hỏi tên chủ tài khoản. Chủ quán dùng ngân hàng khác thì câu hỏi phải đi tiếp sang bên đó.
3. Bạn xem đúng tên rồi xác nhận. Hai bên khác ngân hàng thì lệnh chuyển đi qua hệ thống của NAPAS, nơi nối các ngân hàng với nhau.
4. Kết quả trả về điện thoại.

Đây là bản kể gọn, hệ thống thật còn nhiều lớp kiểm tra và các ngân hàng có kiểu kết nối riêng với nhau. Bản thân mã QR không phải API, nó chỉ mang thông tin. Phần hỏi và trả lời theo mẫu định sẵn đứng sau mới là kiểu việc của API. Bạn chỉ thấy một cái quét, còn phía sau là mấy lượt nộp đơn và trả kết quả.

### AI nằm trong ứng dụng khác

Một ứng dụng chăm khách bỗng có nút "trả lời bằng AI". Thường thì họ không tự làm ra AI. Ứng dụng gửi câu hỏi của khách tới API của hãng AI, nhận câu trả lời rồi hiện lên.

Từ đây suy ra một điều đáng biết: câu bạn gõ có thể đi qua bên thứ ba. Ứng dụng nghiêm túc sẽ ghi chuyện này trong chính sách quyền riêng tư.

## Khóa API là gì, lộ ra thì sao?

Quầy phải biết ai đang nộp đơn. Nên người dùng API được cấp một chuỗi ký tự riêng, gọi là **khóa API** (API key) hoặc token. Ai cầm chuỗi đó thì hệ thống coi là bạn.

Khóa lộ ra, người lạ có thể nộp đơn dưới tên bạn: xem đơn của khách, tạo đơn ảo, hoặc dùng dịch vụ tính tiền vào tài khoản bạn. Giữ nó như giữ mật khẩu:

- Không dán vào nhóm chat, không để lọt vào ảnh chụp màn hình nhờ người sửa lỗi.
- Mỗi phần mềm một khóa riêng, nếu nơi cấp cho phép. Bỏ phần mềm nào thì hủy khóa đó.
- Nghi lộ thì vào trang nơi cấp, hủy khóa cũ và tạo khóa mới. Đổi mật khẩu tài khoản thôi có thể chưa đủ.

## Nghe nói "lỗi API" là lỗi gì?

Là lần nộp đơn không thành. Có ba kiểu hay gặp:

- **Đơn sai mẫu:** gửi thiếu hoặc sai kiểu dữ liệu. Người làm phần mềm phải sửa.
- **Không đủ quyền:** khóa sai hoặc hết hạn. Nối lại tài khoản thường là xong.
- **Quầy quá tải hoặc đóng cửa:** nơi cung cấp đang trục trặc, hoặc bạn hỏi dồn quá mức cho phép. Chờ rồi thử lại.

Người dùng thường gặp chữ này thì đăng xuất, đăng nhập lại, thử sau ít phút. Vẫn lỗi thì chụp màn hình gửi bên làm ứng dụng, nhớ che khóa nếu có.

## Liên quan gì tới bạn

Nhiều shop vẫn chép tay mã vận đơn từ trang này sang Excel, rồi lại dán sang Zalo cho khách. Phần chép qua chép lại ấy API làm thay được. Khi xem một phần mềm quản lý bán hàng, hỏi người tư vấn bốn câu:

1. Có nối thẳng với hãng vận chuyển và sàn tôi đang dùng không, hay phải tải tệp lên bằng tay?
2. Đơn đổi trạng thái thì bao lâu trong phần mềm mới đổi theo?
3. Phần mềm xin những quyền gì trên tài khoản của tôi: chỉ xem, hay được sửa và hủy đơn?
4. Sau này nghỉ không dùng nữa, muốn rút quyền thì vào đâu.

Câu 3 và câu 4 quan trọng nhất. Chỉ cần xem số liệu thì đừng cấp quyền sửa.

## Nguồn

- [Cloudflare – What is an API?](https://www.cloudflare.com/learning/security/api/what-is-an-api/): định nghĩa, mẫu yêu cầu và phản hồi, xác thực, giới hạn số lần hỏi.
- [AWS – API là gì?](https://aws.amazon.com/what-is/api/): API như bản thỏa thuận giữa hai ứng dụng.
- [MDN – API](https://developer.mozilla.org/en-US/docs/Glossary/API): giao diện cho phần mềm, khác giao diện cho người dùng.
- [GHN – GHN Developer](https://developer.ghn.vn/en): các API tạo đơn, tính phí, theo dõi đơn, webhook và ví dụ trạng thái.
- [NAPAS – Dịch vụ chuyển nhanh NAPAS 247 bằng mã VietQR](https://napas.com.vn/dich-vu-chuyen-tien-nhanh-napas-247): chuẩn VietQR, các bước quét mã chuyển tiền.
