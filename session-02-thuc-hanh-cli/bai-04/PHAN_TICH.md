# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output
| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Bẫy |
|---|---|---|---|
| 1 | Cách xem | Thứ tự gốc hoặc xếp hạng giảm dần | Bảng rỗng: `Chưa có nhân viên nào.` |
| 2 | Cộng/xóa và mã; cộng còn hỏi doanh số | Cập nhật hoặc xóa nhân viên | Mã thiếu, số sai giữ nguyên bảng |
| 3 | Không nhập | In cao nhất và thấp nhất | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 | Cách thống kê; ngưỡng nếu cần | Số đạt KPI hoặc trung bình | Ngưỡng sai, bảng rỗng không chia cho 0 |
| Menu | Lựa chọn menu | Gọi chức năng tương ứng | Menu sai báo lỗi |

## 2. Luồng chương trình
1. Tạo bản sao bảng mẫu.
2. Lặp menu chính và các menu phụ.
3. Kiểm tra dữ liệu trước thay đổi bảng.
4. Chọn 5 để kết thúc.

## 3. Xếp hạng: sort() hay sorted()
Chọn `sorted()` vì trả về danh sách mới, không làm thay đổi thứ tự bảng gốc. Vì Python sort ổn định, nhân viên có cùng doanh số giữ thứ tự trong bảng gốc. `sorted()` mất bộ nhớ O(n) cho danh sách kết quả; `sort()` giữ bảng gốc nên không phù hợp yêu cầu.

## 4. Cao nhất và thấp nhất trong một lượt
| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu/cuối | O(n log n) | O(n) nếu dùng danh sách mới |
