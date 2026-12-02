# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Bẫy / lỗi |
|---|---|---|---|
| Xem top k | `k`: số nguyên dương nhập dạng chuỗi | In tối đa k dòng `<hạng>. <tên> - <điểm> điểm`; số dòng không vượt số người hiện có | k sai hoặc không dương: `Lỗi: Số người phải là số nguyên dương`; danh sách rỗng không in dòng hạng nào |
| Cập nhật điểm | Tên `str`, điểm trận `str` trong [-100, 100] | Cộng/trừ điểm, chặn điểm ở 0, in điểm mới và hạng mới | Không tìm thấy: `Lỗi: Không có người chơi <tên>`; điểm không phải số nguyên hoặc ngoài khoảng: `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100` |
| Tra cứu hạng | Tên `str` | `Hạng của <Tên chuẩn trong danh sách>: <h>/<n> (<điểm> điểm).` | Không tìm thấy: `Không có người chơi <tên>` |
| So sánh hiệu năng | Kích thước 500, 1.000, 2.000 | In thời gian ms của `rank_slow` và `rank_fast`, kèm hệ số tăng so với kích thước trước | Benchmark chỉ đọc danh sách giả lập; không đổi danh sách |
| Thoát | Lựa chọn menu `5` | `Đã khóa bảng xếp hạng. GG!` | Lựa chọn menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Sau cập nhật điểm, đối tượng người chơi trong danh sách được cập nhật; danh sách đăng ký vẫn giữ nguyên thứ tự. Với điểm âm vượt quá số điểm hiện tại, điểm mới là 0.

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| `top_slow` | Lặp n lần, mỗi lượt quét phần còn lại để tìm điểm cao nhất, rồi xóa phần tử bằng `pop` | So sánh xấp xỉ n(n-1)/2 lần; tổng dịch chuyển phần tử do pop ở giữa cũng O(n²) | O(n²) |
| `rank_slow` | Gọi `top_slow(players, n)` để xếp toàn bảng rồi tìm tuyến tính người chơi | Chi phí O(n²) tạo bảng + tối đa n kiểm tra tên | O(n²) |

Tra hạng một người vẫn tốn như dựng cả bảng vì `rank_slow` tạo đầy đủ thứ tự xếp hạng trước khi tìm đúng một tên. Bước tìm tên thêm O(n), nhưng bị chi phí O(n²) của top_slow chi phối.

## 3. Thiết kế bản mới; bằng điểm
`top_fast` dùng `sorted(players, key=điểm, reverse=True)` rồi lấy tối đa k phần tử. `sorted` tạo danh sách mới, không đổi thứ tự đăng ký gốc. Tính ổn định nghĩa là các phần tử có cùng khóa vẫn theo thứ tự ban đầu; vì vậy khi bằng điểm, người đăng ký trước vẫn đứng trước, đúng cả khi xếp giảm dần.

`rank_fast` quét để tìm người chơi và ghi nhận điểm cùng vị trí đăng ký, rồi quét danh sách một lần nữa. Khởi tạo hạng là 1; mỗi người có điểm cao hơn, hoặc bằng điểm và có vị trí đăng ký sớm hơn, làm hạng tăng thêm 1. Không cần sắp xếp toàn bảng.

Luồng menu: tạo bản sao danh sách mẫu; lặp nhận lệnh. Top kiểm tra k trước khi gọi `top_fast`; cập nhật gọi `apply_match`, xử lý `ValueError`, rồi gọi `rank_fast`; tra cứu tìm người chơi trước khi in; benchmark đo hai phiên bản; lệnh thoát in thông báo và kết thúc.

## 4. Big-O và số đo

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `top_slow` | O(n²) | O(n) cho bản sao và kết quả |
| `rank_slow` | O(n²) | O(n) cho bảng xếp hạng tạo lại |
| `top_fast` | O(n log n) | O(n) cho kết quả sắp xếp |
| `rank_fast` | O(n) | O(1) |

Đo bằng `timeit` (`number=1`) trên máy chạy bài, Python 3.14; đơn vị ms. Số đo có thể dao động theo tải máy.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 6.3 | 0.08 |
| 1.000 | 28.0 (x4.5) | 0.15 (x1.8) |
| 2.000 | 113.0 (x4.0) | 0.34 (x2.2) |

## Nghiên cứu mở rộng

Timsort là thuật toán sắp xếp ổn định, được Python dùng cho `sorted()` và `list.sort()`. Tính ổn định bảo toàn thứ tự tương đối của các phần tử có cùng khóa. `top_fast` chỉ dùng điểm làm khóa nên tính ổn định trực tiếp bảo toàn thứ tự đăng ký trong nhóm bằng điểm; không cần thêm chỉ số đăng ký vào khóa.

Timsort nhận diện các đoạn (runs) vốn đã tăng hoặc giảm trong dữ liệu, sau đó kết hợp chúng. Khi dữ liệu đã gần có thứ tự, nó tận dụng các runs dài để giảm công việc so sánh và trộn, nên thường nhanh hơn đáng kể so với dữ liệu ngẫu nhiên. Trường hợp xấu nhất vẫn O(n log n); các con số dưới đây là phép đo cụ thể chứ không phải cam kết thời gian.

Chạy `py -3 nghien_cuu.py` để lặp lại phép đo. Script dùng 200.000 phần tử, thời gian trung bình 3 lần gọi `sorted()`; dữ liệu gần xếp được tạo từ dãy tăng rồi xáo trộn các giá trị tại đúng 1% vị trí.

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 31.75 |
| Đã xếp | 2.92 |
| Xếp ngược | 5.06 |
| Đã xếp, đảo 1% | 6.69 |

Ví dụ ổn định: đầu vào `ShadowFox:2350, Bông:1980, KiraVN:2350, MèoMun:1520`; sau `sorted(..., key=điểm, reverse=True)`, hai người 2350 vẫn là ShadowFox rồi KiraVN. Đây cũng là thứ tự đăng ký ban đầu của họ.

Nguồn đã đọc:

1. Python Software Foundation, [Sorting Techniques — Sorting Stability and Complex Sorts](https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts). Nêu bảo đảm ổn định và việc Timsort tận dụng thứ tự có sẵn.
2. Python Software Foundation, [Built-in Types — `list.sort()`](https://docs.python.org/3/library/stdtypes.html#list.sort). Tài liệu API cho biết sắp xếp tại chỗ ổn định.
3. CPython, [Objects/listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt). Ghi chú thiết kế và phân tích triển khai Timsort.
