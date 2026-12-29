# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh mục | Chọn `1`; không nhập khác | Mỗi dòng `i. Mã | Tên | Giá`; cuối `Có n sản phẩm` | Không có |
| Trong khoảng | Chọn `2`, `1`, giá từ và giá đến | Các sản phẩm thỏa `low <= giá <= high` | Khoảng ngược: `Lỗi: Khoảng giá không hợp lệ: <đ> - <đ>` |
| Dưới mức | Chọn `2`, `2`, giá | Sản phẩm có `giá < mức`; list mới | Khoảng không có sản phẩm: `Có 0 sản phẩm` |
| Từ mức | Chọn `2`, `3`, giá | Sản phẩm có `giá >= mức`; list mới | Lựa chọn lọc sai: `Lỗi: Lựa chọn lọc phải từ 1 đến 4` |
| Gợi ý | Chọn `3`, ngân sách | Hai dòng "Vừa túi tiền nhất" và "Rẻ nhất vượt ngân sách" | Không có mỗi loại thì in `không có` |
| Thêm | Chọn `4`, giá, mã, tên | `Đã thêm <mã> ở vị trí <i>` từ 1 | Sai giá, mã, trùng mã hoặc tên rỗng/dài quá 40 ký tự |
| Thoát | Chọn `5` | `Danh mục có n sản phẩm. Tạm biệt!` | Chọn ngoài `1-5`: thông báo chọn lại |

## 2. Luồng chương trình và menu phụ

1. Tạo danh mục và tập mã.
2. In menu chính, đọc chức năng.
3. Chức năng 1: gọi `show_rows(catalog)`.
4. Chức năng 2: in menu phụ; chọn trong khoảng, dưới mức hoặc từ mức.
5. Chức năng 3: chuẩn hóa ngân sách bằng `check_price()`, gọi `suggest()`, in hai kết quả.
6. Chức năng 4: đọc giá, mã, tên; gọi `add_product()` và cập nhật cả danh mục lẫn tập mã.
7. Chức năng 5: in tổng số và thoát.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

Danh mục được xếp theo `(giá, mã)`, nên tuple khóa `(giá,)` đứng trước mọi tuple đầy đủ cùng giá. Vì vậy `bisect_left(catalog, (giá,))` là vị trí đầu nhóm giá đó.

| Giá | `bisect_left(catalog, (giá,))` |
|---|---:|
| 3.990.000 | 1 |
| 4.000.000 | 3 |
| 8.990.000 | 4 |
| 9.000.000 | 6 |

## 4. Mốc "giá đến + 1"

Để lấy cả hai đầu khoảng, dùng `left = bisect_left(catalog, (low,))` và `right = bisect_left(catalog, (high + 1,))`, rồi lát cắt `[left:right]`.

`bisect_right(catalog, (giá đến,))` không tìm chính xác phần tử sau nhóm giá vì tuple đầy đủ khác tuple danh mục và yêu cầu so cả mã. Khi tuple khóa chỉ có giá, `high + 1` tạo mốc sau đúng toàn bộ nhóm giá `high`.

## 5. Big-O

Mỗi truy vấn dùng hai `bisect_left`/một lát cắt, nên tìm kiếm và gợi ý là `O(log n)`. Lát cắt tạo list mới nên kết quả lọc tốn `O(k)` theo số phần tử trả về. Thêm sản phẩm tìm vị trí bằng `bisect_left` trong `O(log n)`, rồi `list.insert()` dịch phần tử sau và có độ phức tạp `O(n)`.
