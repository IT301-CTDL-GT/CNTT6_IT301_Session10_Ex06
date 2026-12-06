# Bài 01 — Phân tích lỗi và cách sửa `Route.insert`

## 1. Lần chèn “Chợ Lớn” với mã cũ

Sau ba lần `append`, vùng lưu trữ có sức chứa 4:

```text
_data = ["Đón khách", "Bến Thành", "Sân bay", None]
_size = 3
_capacity = 4
```

Vòng cũ chạy từ `j = 1` lên `j = 2`, nên lần dịch đầu đã ghi đè “Sân bay”:

| `j` | Phép gán | `_data` sau phép gán |
|---:|---|---|
| 1 | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", None]` |
| 2 | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Bến Thành", "Bến Thành"]` |

“Sân bay” mất ngay ở vòng `j = 1`: ô 2 bị ghi đè trước khi giá trị cũ được chuyển đi. Muốn chèn an toàn, phải dịch từ cuối về đầu:

| `j` | Phép gán | `_data` sau phép gán |
|---:|---|---|
| 3 | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Sân bay", "Sân bay"]` |
| 2 | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", "Sân bay"]` |

Sau khi ghi “Chợ Lớn” vào ô 1, danh sách là `["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]`. Có đúng **2 tham chiếu được dịch**, tương ứng `n - i = 3 - 1`.

## 2. Vì sao lần chèn thứ hai lỗi?

Sau lần chèn thứ nhất, `_size = 4` và `_capacity = 4`. Vùng đã đầy. Mã cũ không gọi `_resize` trước khi dịch; ở lượt cuối, nó cố ghi `_data[4]`, vượt chỉ số hợp lệ lớn nhất là 3 nên phát sinh `IndexError`. Mã cũ còn chưa chuẩn hóa chỉ số âm: `-1` được đưa thẳng vào `range(-1, 4)`, thay vì đổi thành chỉ số 3. Theo đặc tả, `-1` chèn trước điểm cuối; `-99` với lộ trình 4 điểm phải chèn vào đầu.

Bản sửa chuẩn hóa chỉ số trước, mở rộng vùng nếu đầy, rồi dịch từ `_size` lùi về `index`. Mỗi vòng chỉ ghi ô đang trống hoặc ô vừa được giải phóng.

## 3. Số tham chiếu cần dịch và độ phức tạp

Với lộ trình 6 điểm, chèn tại `i` cần dịch `6 - i` tham chiếu:

| Chỉ số chèn | Số tham chiếu dịch |
|---:|---:|
| 0 | 6 |
| 2 | 4 |
| `len(route)` = 6 | 0 |

Chèn ở đầu là trường hợp xấu nhất: `O(n)`. Chèn ở cuối khi còn chỗ là trường hợp tốt nhất: `O(1)`. Nếu vùng đầy, thao tác cần mở rộng và chép các điểm hiện có, nên riêng lần chèn đó tốn `O(n)`.

## 4. Bộ dữ liệu kiểm thử

| Trường hợp | Dữ liệu đầu vào | Kết quả mong đợi | Kết quả chạy |
|---|---|---|---|
| Lộ trình rỗng | `insert(0, "Đón khách")` | `["Đón khách"]`, 0 lần dịch | Khớp |
| Vùng đầy | `["A", "B", "C", "D"]`, chèn `"X"` tại 1 | `["A", "X", "B", "C", "D"]`, sức chứa tăng gấp đôi, 3 lần dịch | Khớp |
| Chỉ số âm | `["A", "B", "C"]`, chèn `"X"` tại -1 rồi `"Y"` tại -99 | `["Y", "A", "B", "X", "C"]` | Khớp |
| Chỉ số vượt | `["A", "B"]`, chèn `"C"` tại 99 | `["A", "B", "C"]`, 0 lần dịch | Khớp |

Các trường hợp này được kiểm tra bằng `unittest` trong `test_lo_trinh.py`. Chạy từ thư mục `Bai01` bằng lệnh `python -m unittest -v`.
