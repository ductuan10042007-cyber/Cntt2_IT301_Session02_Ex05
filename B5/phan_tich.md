# PHÂN TÍCH IT301 – SESSION01 – EX05

## 1. Phân tích nguyên nhân lỗi

### 1.1. Vì sao gian hàng đủ hàng vẫn bị báo SP01?

Trong mã cũ có dòng:

```python
result = products[0]["code"]
```

Dòng này lấy mã sản phẩm đầu tiên làm kết quả mặc định ngay cả khi chưa kiểm tra sản phẩm đó có hết hàng hay không.

Vì vậy, khi gian hàng có đủ hàng và vòng lặp không tìm thấy sản phẩm hết hàng, biến `result` vẫn giữ nguyên `"SP01"`.

Dòng này cũng gây lỗi `IndexError` khi danh sách rỗng. Khi `products = []`, truy cập `products[0]` không hợp lệ vì danh sách không có phần tử nào.

Cách sửa là khởi tạo `result` bằng `None`, hoặc trả về trực tiếp `(None, checked)` sau khi vòng lặp kết thúc.

### 1.2. Bảng chạy tay trên gian hàng 6 sản phẩm

Gian hàng ban đầu:

| Sản phẩm | Tồn kho |
|---|---:|
| SP01 | 12 |
| SP02 | 0 |
| SP03 | 5 |
| SP04 | -2 |
| SP05 | 30 |
| SP06 | 0 |

Mã cũ khởi tạo `result = "SP01"` và không dừng vòng lặp khi tìm thấy sản phẩm hết hàng.

| Lượt | checked | p["code"] | p["stock"] | result sau lượt |
|---:|---:|---|---:|---|
| 1 | 1 | SP01 | 12 | SP01 |
| 2 | 2 | SP02 | 0 | SP02 |
| 3 | 3 | SP03 | 5 | SP02 |
| 4 | 4 | SP04 | -2 | SP02 |
| 5 | 5 | SP05 | 30 | SP02 |
| 6 | 6 | SP06 | 0 | SP06 |

Kết quả cuối là `SP06` vì mỗi lần gặp sản phẩm có tồn kho bằng 0, chương trình lại ghi đè `result`. SP06 là sản phẩm cuối cùng thỏa mãn điều kiện nên kết quả bị thay đổi thành SP06.

### 1.3. Điều kiện kiểm tra tồn kho

Mã cũ sử dụng:

```python
if p["stock"] == 0:
```

Điều kiện này chỉ phát hiện sản phẩm có tồn kho đúng bằng 0, bỏ sót sản phẩm có tồn kho âm.

Theo quy tắc nghiệp vụ, sản phẩm hết hàng khi tồn kho từ 0 trở xuống. Điều kiện đúng là:

```python
if p["stock"] <= 0:
```

### 1.4. Cách dừng ngay khi tìm thấy

Trong vòng lặp, khi gặp sản phẩm đầu tiên có tồn kho nhỏ hơn hoặc bằng 0, sử dụng `return` để trả kết quả ngay:

```python
if p["stock"] <= 0:
    return p["code"], checked
```

Lệnh `return` kết thúc hàm ngay lập tức, không kiểm tra những sản phẩm phía sau.

Nếu vòng lặp chạy hết mà không tìm thấy sản phẩm hết hàng, trả về:

```python
return None, checked
```

`None` biểu thị chưa tìm thấy sản phẩm hết hàng.

## 2. Độ phức tạp thuật toán

Gọi n là số sản phẩm trong gian hàng.

### 2.1. Trường hợp tốt nhất

Sản phẩm hết hàng nằm ngay ở vị trí đầu tiên.

- Chương trình chỉ kiểm tra 1 sản phẩm.
- Số sản phẩm đã xét: 1.
- Độ phức tạp: O(1).

### 2.2. Trường hợp xấu nhất

Sản phẩm hết hàng nằm cuối danh sách hoặc không có sản phẩm nào hết hàng.

- Chương trình phải kiểm tra toàn bộ n sản phẩm.
- Số sản phẩm đã xét: n.
- Độ phức tạp: O(n).

### 2.3. Độ phức tạp của hàm

Khi đánh giá độ phức tạp tổng quát của thuật toán tìm kiếm, thường dùng trường hợp xấu nhất.

Lý do là trường hợp xấu nhất cho biết giới hạn thời gian cần thiết tối đa theo kích thước đầu vào, giúp dự đoán hiệu năng và bảo đảm chương trình vẫn xử lý được khi dữ liệu không thuận lợi.

Vì vậy, độ phức tạp trường hợp xấu nhất của hàm đã sửa là O(n).

## 3. So sánh mã cũ và mã đã sửa

### 3.1. Mã cũ

Mã cũ không dừng khi tìm thấy sản phẩm hết hàng. Vòng lặp luôn chạy đến cuối danh sách.

Với mọi gian hàng có n sản phẩm:

- Số sản phẩm đã xét: n.
- Độ phức tạp: O(n).

### 3.2. Mã đã sửa

Mã mới sử dụng `return` ngay khi tìm thấy sản phẩm đầu tiên có tồn kho nhỏ hơn hoặc bằng 0.

- Nếu sản phẩm hết hàng ở đầu: xét 1 sản phẩm.
- Nếu sản phẩm hết hàng ở cuối: xét n sản phẩm.
- Nếu không có sản phẩm hết hàng: xét n sản phẩm.

### 3.3. Tình huống 3.000 gian hàng

Giả sử mỗi gian hàng có 1.000 sản phẩm và hầu hết đều có sản phẩm hết hàng ngay ở đầu trang.

**Mã cũ:**

Mỗi gian hàng luôn xét 1.000 sản phẩm.

3.000 × 1.000 = 3.000.000 sản phẩm.

**Mã đã sửa:**

Mỗi gian hàng chỉ xét 1 sản phẩm.

3.000 × 1 = 3.000 sản phẩm.

Như vậy, mã đã sửa giảm số sản phẩm cần kiểm tra từ khoảng 3.000.000 xuống còn 3.000, tương đương giảm 1.000 lần trong tình huống này.

## 4. Kết luận

Mã cũ có bốn lỗi chính:

1. Khởi tạo kết quả bằng sản phẩm đầu tiên thay vì giá trị `None`.
2. Dùng `== 0` nên bỏ sót tồn kho âm.
3. Không dừng vòng lặp khi tìm thấy sản phẩm hết hàng đầu tiên.
4. Truy cập `products[0]` khiến danh sách rỗng gây `IndexError`.

Mã mới khắc phục bằng cách đếm số sản phẩm đã xét, kiểm tra `stock <= 0`, trả kết quả ngay khi tìm thấy và trả `(None, checked)` nếu không tìm thấy.

Thuật toán có độ phức tạp tốt nhất O(1), xấu nhất O(n), phù hợp với yêu cầu kiểm tra nhanh các gian hàng trước giờ Flash Sale.