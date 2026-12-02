# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output
| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Bẫy |
|---|---|---|---|
| 1 | Không nhập | In kho và dòng tổng | Kho rỗng: `Kho sách đang trống.` |
| 2 | Mã; nếu có mã thì nhập số lượng, nếu mới thì tên, giá, số lượng | Cộng tồn hoặc thêm đầu sách cuối kho | Số, tên, mã sai có thông báo cụ thể; kho không đổi |
| 3 | Mã và số lượng bán | Trừ tồn và in số còn lại | Mã thiếu, số lượng sai hoặc bán quá tồn |
| 4 | Không nhập | In Top 3 tồn giảm dần | Kho rỗng: `Kho sách đang trống.` |
| Menu | Lựa chọn 1-5 | Gọi chức năng tương ứng | Lựa chọn sai báo lỗi và hỏi lại |

## 2. Luồng chương trình
1. Tạo bản sao kho sách mẫu.
2. Lặp menu; đọc đầu vào và chuyển sang chức năng tương ứng.
3. Xử lý mọi `ValueError` tại menu để không dừng chương trình.
4. Lựa chọn 5 kết thúc chương trình.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ
Top 3 dùng `sorted()` tạo danh sách mới, nên thứ tự kho gốc không thay đổi và phần tử bằng nhau giữ thứ tự ban đầu vì Python sort ổn định.
Bộ nhớ phụ theo cách này là O(n) cho danh sách con trỏ trong xếp hạng; sau đó chỉ lấy k phần tử đầu.

## 4. Big-O
| Chức năng | Big-O |
|---|---|
| Tổng kho | O(n) |
| Tìm/Tra cứu | O(n) |
| Nhập thêm/Bán | O(n) cho tìm mã cộng O(1) cập nhật |
| Top 3 | O(n log n) |
