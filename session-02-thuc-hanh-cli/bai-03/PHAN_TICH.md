# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output
| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Bẫy |
|---|---|---|---|
| 1 | Cách xem và k nếu cần | Toàn bộ, k đầu hoặc k cuối | k không dương báo lỗi; menu phụ sai báo `Lựa chọn không hợp lệ.` |
| 2 | Mã, họ tên, hành lý | Chèn đúng vị trí tăng dần | Mã trùng, mã sai, tên trống, hành lý ngoài 0-40 |
| 3 | Cách tìm và mã | Tìm thấy/không thấy kèm số so sánh | Mã sai định dạng |
| 4 | Không nhập | Tổng kg và số hành khách vượt 20 kg | Danh sách rỗng cho kết quả 0 |
| Menu | Lựa chọn menu | Gọi chức năng tương ứng | Menu sai báo đúng thông báo |

## 2. Luồng chương trình
1. Tạo bản sao danh sách mẫu đã tăng dần.
2. Lặp menu chính; chuyển sang menu phụ khi cần.
3. Chuẩn hóa và kiểm tra dữ liệu trước khi thay đổi danh sách.
4. Lựa chọn 5 kết thúc.

## 3. Số lần so sánh của hai cách tìm
| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

Tìm có dừng sớm có lợi khi mã cần tìm/không có xuất hiện trước cuối danh sách. Hai cách đều O(n) xấu nhất; tìm có dừng sớm có thể chỉ O(1) tốt nhất.

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê
Tìm vị trí chèn mất O(n) so sánh phần tử; `list.insert()` dịch các phần tử phía sau tốn O(n), tổng chi phí O(n).
Thống kê hành lý duyệt một lần và chỉ dùng hai biến đếm nên bộ nhớ phụ O(1).
