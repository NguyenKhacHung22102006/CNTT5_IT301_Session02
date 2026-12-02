# Phân tích và thiết kế: đối soát VNPAY

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Trường hợp biên / lỗi |
|---|---|---|---|
| Xem tóm tắt | Hai sổ; mỗi sổ là list giao dịch `[mã: str, tiền: int]` | Mỗi sổ in số giao dịch và tổng tiền đã định dạng | Sổ rỗng cho `(0, 0)`, in tổng `0đ` |
| Thêm giao dịch | Chọn sổ `1`/`2`, mã `str`, số tiền `str` | Chuẩn hóa mã thành chữ hoa; thêm cuối sổ và báo số lượng mới | Mã không đúng mẫu: `Mã giao dịch phải gồm VP và 4 chữ số trở lên`; trùng mã: `Mã <MÃ> đã có trong sổ`; tiền không phải số nguyên dương: `Số tiền phải là số nguyên dương`. Lỗi được in với tiền tố `Lỗi:` và sổ không đổi. Sổ chọn sai: `Lựa chọn không hợp lệ.` |
| Đối soát | Hai sổ; chọn giải pháp `1` hoặc `2` | In giao dịch chỉ có ở hệ thống, chỉ có ở ngân hàng, và giao dịch lệch tiền; mã tăng dần | Sổ rỗng: mọi mã sổ kia nằm trong nhóm chỉ có ở; nhóm không có phần tử in `(không có)`. Thứ tự và nội dung sổ không đổi. Chọn giải pháp sai: `Lựa chọn không hợp lệ.` |
| Đo so sánh | Kích thước cố định 1.000, 2.000, 4.000; hàm benchmark dùng `sizes` và `number` | In thời gian ms và tỷ lệ so với kích thước trước | Hàm benchmark trả về số đo dương; không thay đổi sổ giả lập trong lúc đối soát. |
| Thoát | Chọn `5` | `Đã lưu biên bản đối soát. Tạm biệt!` | Lựa chọn menu chính khác `1`-`5` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi tiếp tục menu. |

## 2. Luồng chương trình
Tạo hai bản sao từ `make_books()`, sau đó lặp menu chính đến khi người dùng chọn 5. Tóm tắt gọi `summary` cho mỗi sổ; thêm và đối soát gọi menu phụ tương ứng; đo thời gian gọi benchmark trên ba kích thước đã quy định. Các lựa chọn menu được so sánh dưới dạng chuỗi nên đầu vào không phải số cũng được xử lý như lựa chọn không hợp lệ, không làm dừng chương trình.

## 3. Hai giải pháp đối soát

### Giải pháp 1
Với từng mã ở sổ hệ thống, duyệt sổ ngân hàng để tìm mã tương ứng và so tiền. Sau đó, với từng mã ở ngân hàng, duyệt sổ hệ thống để tìm mã. Cuối cùng sắp xếp ba nhóm kết quả. Cách này không sửa sổ gốc.

Mã giả:
```text
for mỗi giao dịch hệ thống:
    tìm tuần tự mã đó trong sổ ngân hàng
    không thấy -> thêm mã vào only_system
    thấy nhưng tiền khác -> thêm (mã, tiền hệ thống, tiền ngân hàng)
for mỗi giao dịch ngân hàng:
    tìm tuần tự mã đó trong sổ hệ thống
    không thấy -> thêm mã vào only_bank
sắp xếp các nhóm kết quả theo mã; trả về ba nhóm
```

Trên dữ liệu mẫu, sau khi tìm không phụ thuộc thứ tự:
```text
Hệ thống: VP1001 VP1002 VP1003 VP1005 VP1006
Ngân hàng: VP1001 VP1002 VP1003 VP1004 VP1006
Chỉ hệ thống: VP1005 | Chỉ ngân hàng: VP1004
Lệch: VP1003 (89.000đ, 98.000đ)
```

### Giải pháp 2
Tạo hai bản sao được sắp xếp theo mã, rồi dùng hai con trỏ để trộn như merge của merge sort. Mã nhỏ hơn chỉ xuất hiện ở sổ tương ứng; mã bằng nhau được so tiền. Vì thao tác chỉ đọc trên bản sao đã sắp, sổ gốc giữ nguyên và các nhóm kết quả đã có thứ tự.

Mã giả:
```text
system_copy = sắp xếp bản sao system theo mã
bank_copy = sắp xếp bản sao bank theo mã
i = j = 0
while cả hai con trỏ chưa hết:
    mã nhỏ hơn -> thêm vào nhóm chỉ có ở sổ đó, tăng con trỏ tương ứng
    mã bằng nhau -> so tiền, nếu khác thì lưu giao dịch lệch; tăng cả hai
thêm phần còn lại của sổ chưa hết vào nhóm chỉ có ở sổ đó
trả về ba nhóm
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(nm + n log n + m log m), thường viết O(nm); số đo bên dưới | O(n log n + m log m), sau sắp xếp merge O(n+m); số đo bên dưới |
| Bộ nhớ phụ | O(r), với r là tổng số phần tử kết quả; không sao chép đầu vào | O(n+m+r), gồm hai bản sao đã sắp xếp và kết quả |
| Độ dễ đọc | Cách tìm tuyến tính trực tiếp, dễ hiểu với dữ liệu nhỏ | Thêm bước sắp xếp và quản lý hai con trỏ, cần hiểu thao tác merge |
| Dễ bảo trì | Ít bước nhưng các vòng tìm kiếm lồng nhau dễ chậm khi dữ liệu tăng | Quy tắc phân nhánh theo mã rõ ràng; có thể mở rộng kiểm tra sau khi dữ liệu được sắp |
| Phù hợp ngày sale | Không phù hợp do thời gian tăng gần bậc hai | Phù hợp hơn với 100.000 giao dịch; thời gian tăng theo sắp xếp và duyệt |

Đo bằng `timeit` (`number=1`) trên máy chạy bài, Python 3.14; đơn vị ms. Các số là một lần đo nên có thể dao động theo tải máy.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 24.8 | 0.5 |
| 2.000 | 107.5 (x4.3) | 1.3 (x2.5) |
| 4.000 | 435.8 (x4.1) | 2.5 (x2.0) |

Lựa chọn: dùng giải pháp 2 cho ngày sale. Trong lần đo này, với 4.000 giao dịch, giải pháp 2 mất khoảng 2.5 ms so với khoảng 435.8 ms của giải pháp 1; việc sắp xếp các bản sao và duyệt tuyến tính vừa đáp ứng yêu cầu hiệu năng vừa bảo toàn sổ kiểm toán.
