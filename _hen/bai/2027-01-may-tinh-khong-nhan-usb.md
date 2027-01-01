---
loai: bai
chuyen_muc: meo-cong-nghe
tieu_de: Máy tính không nhận USB: cách xử lý, tránh mất dữ liệu
duong_dan: may-tinh-khong-nhan-usb
tu_khoa: máy tính không nhận USB
mo_ta: Máy tính không nhận USB thì đổi cổng, thử máy khác, xem Disk Management để biết thiếu ký tự ổ hay hỏng. Kèm cảnh báo lúc nào không được bấm Format.
sapo: Khi máy tính không nhận USB, cắm sang cổng khác rồi thử trên một máy khác để biết lỗi ở đâu. Máy hiện câu hỏi Format thì bấm Cancel, vì bấm đồng ý là xóa sạch dữ liệu trong đó.
ngay_dang: 2027-01-26
dang_luc: 2027-01-26T07:00+07:00
anh_alt: Ảnh bìa hướng dẫn xử lý khi máy tính không nhận USB
---
## Điều cần nhớ trước khi sửa

USB đang chứa file duy nhất của bạn thì làm theo ba điều này:

- Không bấm **Format**, **Initialize** (Khởi tạo) hay **New Simple Volume**, dù Windows có gợi ý.
- Không chép thêm gì vào USB. Dữ liệu mới có thể đè lên file cũ còn cứu được.
- Lúc đọc được, lúc không thì tranh thủ chép file cần nhất ra trước, sửa sau.

## Máy tính không nhận USB: lỗi ở cổng, ở máy hay ở USB?

1. Rút ra, cắm thẳng vào cổng khác trên máy. Máy bàn thì dùng cổng phía sau thùng máy. Bỏ bộ chia USB, vì loại không có nguồn riêng có thể không đủ điện cho ổ cứng rời.
2. Cắm một thiết bị khác, như chuột, vào đúng cổng vừa rồi.
3. Cắm USB vào máy tính khác.

| Chuột ở cổng đó | USB ở máy khác | Kết luận |
|---|---|---|
| Chạy | Đọc được | Lỗi ở Windows trên máy bạn |
| Không chạy | Đọc được | Cổng USB của máy bạn |
| Chạy | Không đọc được | USB hỏng hoặc hỏng hệ thống tệp |

Điện thoại và ổ cứng rời thì đổi cả cáp. Có loại cáp chỉ sạc, không truyền dữ liệu, cắm vào máy vẫn vào điện mà không hiện gì. Điện thoại Android còn phải mở khóa và chọn **Truyền tệp** trong thông báo USB.

Restart máy tính một lần rồi cắm lại. Chưa được thì xem tiếp Windows có thấy USB không.

## Mở Disk Management để xem Windows thấy gì

Windows 10 và 11 đều có công cụ này. Bấm chuột phải vào nút Start, chọn **Disk Management** (Quản lý đĩa). Tìm ổ có dung lượng gần bằng USB, có chữ **Removable**. Nhìn thôi, đừng bấm gì vội.

| Thấy gì | Nghĩa là | Làm gì |
|---|---|---|
| Healthy nhưng không có ký tự như E: | Thiếu ký tự ổ | Gán ký tự, không mất dữ liệu |
| RAW | Windows không đọc được hệ thống tệp | Cứu dữ liệu trước |
| Unallocated (Chưa phân bổ) | Không thấy phân vùng nào | Cứu dữ liệu trước |
| No Media | Phần nhớ bên trong không trả lời | Thường là hỏng phần cứng |
| Không thấy ổ nào mới | Chưa nhận ra thiết bị | Xem phần Device Manager |

**Gán ký tự ổ:** bấm chuột phải vào phân vùng của USB, chọn **Change Drive Letter and Paths**, bấm **Add**, chọn một chữ chưa dùng như H rồi **OK**. USB hiện trong This PC là xong. Làm đúng ổ USB, đừng đổi chữ của ổ C.

USB từng dùng trên máy Mac có thể được định dạng kiểu riêng của Apple, như APFS, nên Windows không mở được. File vẫn còn. Cắm lại vào máy Mac, chép ra rồi tính tiếp.

## Không thấy USB ở đâu cả: xem Device Manager

1. Bấm chuột phải vào Start, mở **Device Manager**. Để cửa sổ đó, rút rồi cắm USB, xem dòng nào vừa hiện.
2. Có dòng kèm dấu chấm than vàng thì mở **Properties**, đọc ô **Device status**.
3. Bấm chuột phải vào dòng đó, chọn **Uninstall device**. Rút USB ra, chờ 1 phút, cắm lại để Windows nạp driver mới.

**Code 43** là thiết bị tự báo hỏng hóc nên Windows dừng nó. Mã này hiện trên mọi máy thì gần như chắc USB hỏng. **Code 28** là chưa có driver, hay gặp ở máy quét, đầu đọc thẻ. Khi đó lấy driver từ trang của hãng thiết bị.

Ổ cứng rời đang chạy thì tự ngắt: gõ **power plan** vào ô tìm kiếm, mở **Choose a power plan**, chọn **Change plan settings > Change advanced power settings**. Mở nhánh **USB settings**, đặt **USB selective suspend** thành **Disabled**. Đây là chế độ cho cổng USB nghỉ để tiết kiệm điện. Một số laptop không có mục này, khi đó bỏ qua.

## Máy đòi Format thì làm sao?

Bấm **Cancel**. Câu này chỉ có nghĩa là Windows không hiểu cách USB sắp xếp dữ liệu, bên trong có thể vẫn còn nguyên. Làm theo thứ tự:

1. Thử trên máy khác, kể cả máy Mac. Có máy đọc được thì chép hết ra.
2. File quan trọng mà không máy nào đọc được thì dừng, đem tới nơi cứu dữ liệu. Càng thử nhiều, cơ hội càng giảm.
3. File không quan trọng, USB vẫn có ký tự ổ: thử sửa bằng Command Prompt quyền quản trị, thay E bằng đúng chữ của USB:

`chkdsk E: /f`

> Lệnh này ghi lại thông tin trên USB. Microsoft lưu ý việc sửa ổ định dạng FAT đôi khi làm mất dữ liệu, mà phần lớn USB dùng FAT32 hoặc exFAT. Chỉ chạy khi bạn chấp nhận mất file. Ổ RAW thì lệnh không sửa được.

4. Đã chép hết hoặc không cần gì nữa thì mới Format. Chọn **exFAT** nếu hay chuyển qua lại giữa Windows và Mac. Format xong vài hôm lại lỗi thì bỏ USB đó đi.

## Cắm vào được nhưng file biến mất, chỉ còn lối tắt

USB vừa cắm ở máy công cộng về mà thư mục biến thành biểu tượng lối tắt có mũi tên thì nhiều khả năng đã dính mã độc. Đừng bấm đúp vào các lối tắt đó. Mở This PC, bấm chuột phải vào ổ USB, chọn **Scan with Microsoft Defender** và để quét xong. Windows 11 có khi giấu mục này sau **Show more options** (Hiện thêm tùy chọn).

File gốc nhiều khi vẫn nằm đó, chỉ bị mã độc gắn nhãn ẩn và nhãn hệ thống. Bật **Hidden items** (Mục ẩn) chưa đủ để thấy chúng. Quét xong, mở **Folder Options** (Tùy chọn thư mục) của File Explorer, vào thẻ **View**, chọn hiện tệp ẩn và bỏ dấu ở **Hide protected operating system files**. Chép tài liệu ra, bỏ lại mọi tệp `.exe`, `.vbs`, `.lnk` lạ, rồi đánh dấu ô đó lại như cũ để khỏi lỡ tay xóa tệp của Windows.

## Liên quan gì tới bạn

Đem bài ra tiệm photocopy bằng USB thì chỉ bỏ vào đó đúng file cần in, loại PDF càng tốt. Bản gốc để ở nhà hoặc trong My Documents (Cloud của tôi) của Zalo. Máy ở tiệm cắm hàng chục USB mỗi ngày, về nhà nên quét trước khi mở.

USB chữ ký số (token) của kế toán thì khác USB chứa file. Nó thường không hiện thành ổ để bạn mở, nên không thấy trong This PC chưa chắc là hỏng. Cắm vào mà phần mềm ký không nhận, hãy gọi nhà cung cấp chữ ký số, tuyệt đối đừng Format hay xóa gì trên đó.

## Nguồn

- [Microsoft Learn – Troubleshoot Disk Management](https://learn.microsoft.com/en-us/troubleshoot/windows-server/backup-and-storage/troubleshoot-disk-management): ý nghĩa RAW, Unallocated, cảnh báo Format xóa dữ liệu.
- [Microsoft Learn – Change a drive letter](https://learn.microsoft.com/en-us/windows-server/storage/disk-management/change-a-drive-letter): gán ký tự ổ.
- [Microsoft Learn – USB Device not recognized](https://learn.microsoft.com/en-us/previous-versions/troubleshoot/windows-server/usb-device-not-recognized-error): gỡ rồi cắm lại, bộ chia không nguồn, tắt selective suspend.
- [Microsoft – Mã lỗi trong Trình quản lý Thiết bị](https://support.microsoft.com/vi-vn/windows/hardware/drivers/error-codes-in-device-manager-in-windows): Code 28, Code 43.
- [Microsoft Learn – chkdsk](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/chkdsk): tác dụng của `/f` và lưu ý với ổ FAT.
- [Apple – Định dạng hệ thống tệp trong Tiện ích ổ đĩa](https://support.apple.com/vi-vn/guide/disk-utility/dsku19ed921c/mac): APFS, exFAT.
- [Microsoft – Worm:VBS/Jenxcus.K](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Worm%3AVBS%2FJenxcus.K&ThreatID=2147681763): mã độc giấu file gốc trên USB và thay bằng lối tắt.
- [Microsoft – The Old New Thing: Hiding files from Explorer](https://devblogs.microsoft.com/oldnewthing/20050419-50/?p=35853): vì sao file vừa ẩn vừa là tệp hệ thống vẫn không hiện.
- [Microsoft – Stay protected with the Windows Security app](https://support.microsoft.com/en-us/windows/security/windows-security/stay-protected-with-the-windows-security-app): quét riêng một ổ hoặc thư mục.
