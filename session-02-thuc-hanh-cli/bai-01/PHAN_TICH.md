# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output
| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Bẫy |
|---|---|---|---|
| 1 | Không nhập | In từng đơn, số thứ tự và dòng tổng | Danh sách rỗng: `Danh sách đơn đang trống.` |
| 2 | Mã, người nhận, quận, tiền thu hộ | Chuẩn hóa dữ liệu và thêm vào cuối | Báo từng lỗi trong `add_order`; danh sách không đổi |
| 3 | Mã đơn | Tìm thấy/không thấy kèm số lần so sánh | Chuẩn hóa hoa-thường và khoảng trắng |
| 4 | Tên quận | `Quận <tên> có <k> đơn.` | Quận trống báo `Lỗi: Quận không được để trống` |
| Menu | Lựa chọn 1-5 | Gọi chức năng tương ứng | Lựa chọn sai hoặc trống báo lỗi và hỏi lại |

## 2. Luồng chương trình
1. Tạo bản sao danh sách mẫu.
2. In menu và đọc lựa chọn.
3. Với lựa chọn 1-4, gọi hàm nghiệp vụ rồi in kết quả.
4. Lặp lại; lựa chọn 5 in lời tạm biệt và kết thúc.

## 3. Số lần so sánh của tra cứu
| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 | 1 |
| Mã ở cuối | 5 | n |
| Mã không có | 5 | n |

## 4. Big-O
| Chức năng | Big-O | Lý do |
|---|---|---|
| Xem và tính tổng | O(n) | Duyệt danh sách một lần |
| Tra cứu | O(n) | Duyệt từ đầu, dừng khi trúng |
| Thêm đơn | O(n) | Kiểm tra trùng mã tuyến tính |
| Đếm theo quận | O(n) | Duyệt toàn bộ danh sách |
