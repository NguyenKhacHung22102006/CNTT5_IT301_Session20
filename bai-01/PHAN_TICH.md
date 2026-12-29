# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem kho | Chọn `1`; không nhập dữ liệu khác | `i. Mã | Tên` cho từng sản phẩm, vị trí bắt đầu từ 0 | Không có |
| Tra mã | Chọn `2`, một chuỗi mã | `Tìm thấy <mã> | <tên> ở vị trí <i> (<k> lần xét)` hoặc `Không có <mã> (<k> lần xét)` | Mã sai: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số` |
| Thêm sản phẩm | Chọn `3`, mã và tên | `Đã thêm <mã> ở vị trí <i>` | Mã sai, mã trùng, tên rỗng hoặc dài quá 30 ký tự |
| Thoát | Chọn `4` | `Kho có <n> sản phẩm. Tạm biệt!` | Chọn khác `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| Kho rỗng | Tra hoặc thêm | Tra: không có, 0 lần xét; thêm: chèn tại vị trí 0 | Không có |

## 2. Luồng chương trình

1. Tạo kho mẫu bằng `make_stock()`.
2. In menu và đọc lựa chọn.
3. Chức năng 1: duyệt kho bằng vị trí và in từng dòng.
4. Chức năng 2: chuẩn hóa mã bằng `check_code()`, gọi `find_item()`, rồi in kết quả.
5. Chức năng 3: đọc mã và tên, gọi `add_item()` trong khối bắt `ValueError`, rồi in vị trí chèn.
6. Chức năng 4: in tổng số sản phẩm và kết thúc vòng lặp.
7. Lựa chọn sai: in thông báo và quay lại menu.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

**Giải thuật**

1. `lo = 0`, `hi = len(items) - 1`, `steps = 0`.
2. Khi `lo <= hi`, lấy `mid = (lo + hi) // 2`, tăng `steps`.
3. Nếu `items[mid][0] == code`, trả `(mid, steps)`.
4. Nếu mã giữa nhỏ hơn mã cần tìm, đặt `lo = mid + 1`.
5. Ngược lại đặt `hi = mid - 1`.
6. Nếu vòng lặp kết thúc, trả `(None, steps)`.

**Lưu đồ:** `lo > hi` -> không có; so giữa -> bằng thì tìm thấy; nhỏ hơn cần tìm thì dịch `lo`; lớn hơn cần tìm thì dịch `hi`.

| Mã tra | Các bước `lo, hi, mid` |
|---|---|
| `PNJ1003` | `(0,6,3)` mã 1017 lớn -> `hi=2`; `(0,2,1)` 1008 lớn -> `hi=0`; `(0,0,0)` tìm thấy, 3 lần xét |
| `PNJ1030` | `(0,6,3)` 1017 nhỏ -> `lo=4`; `(4,6,5)` 1026 nhỏ -> `lo=6`; `(6,6,6)` tìm thấy, 3 lần xét |
| `PNJ1020` | `(0,6,3)` 1017 nhỏ -> `lo=4`; `(4,6,5)` 1026 lớn -> `hi=4`; `(4,4,4)` 1021 nhỏ -> `lo=5`; kết thúc, 3 lần xét |

## 4. Vì sao `lo <= hi`; vì sao vòng lặp dừng

Nếu dùng `lo < hi`, khi đoạn chỉ còn một phần tử, chẳng hạn mã đầu hoặc mã cuối, phần tử có thể không bao giờ được xét. Điều kiện `lo <= hi` giữ phần tử cuối của đoạn đóng `[lo, hi]` để được kiểm tra.

Mỗi lần lặp làm `lo` tăng ít nhất 1 hoặc `hi` giảm ít nhất 1. Vì vậy đoạn `[lo, hi]` nhỏ dần và sau hữu hạn bước trở thành rỗng.

## 5. Số lần xét nhiều nhất và Big-O

Tìm trên `n` phần tử xét nhiều nhất `floor(log2(n)) + 1` lần, nên tra cứu là `O(log n)`. `insert_position` cũng là `O(log n)`, nhưng `list.insert()` dịch các phần tử phía sau nên thêm sản phẩm là `O(n)` tổng thể.
