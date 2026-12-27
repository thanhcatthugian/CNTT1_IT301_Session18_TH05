# Phân tích và thiết kế: bộ lọc sắp xếp Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem sản phẩm** | Lựa chọn menu `1` (`str` ép sang `int`) | Danh sách sản phẩm hiện tại theo đúng thứ tự đăng bán, định dạng:<br>`k. <mã> \| <tên> \| <giá>k \| <đánh giá> sao \| <đã bán> đã bán` | - Không bị ảnh hưởng sau khi chạy chức năng 2 (nhờ `products.copy()`, không sửa danh sách gốc). |
| **2. Sắp xếp theo tiêu chí** | Chuỗi tiêu chí `text` (`str`), các tiêu chí cách nhau bởi dấu phẩy | In dòng `Sắp xếp theo: <tc1> > <tc2> ...` rồi in danh sách sản phẩm đã xếp theo thứ tự ưu tiên | - Ngoài `ALLOWED`: `Lỗi: Tiêu chí không hợp lệ: <tc>`<br>- Lặp tiêu chí: `Lỗi: Tiêu chí bị lặp: <tc>`<br>- Hai chiều cùng một trường: `Lỗi: Tiêu chí mâu thuẫn: <tc>`<br>- Chuỗi rỗng / chỉ dấu phẩy & khoảng trắng: `Lỗi: Cần ít nhất một tiêu chí`<br>- Chuỗi xấu (hoa/thường, thừa dấu cách, dấu phẩy thừa): tự chuẩn hóa và bỏ phần rỗng.<br>- Bằng nhau ở mọi tiêu chí: giữ nguyên thứ tự đăng bán. |
| **3. Đăng bán sản phẩm** | - `name` (`str`)<br>- `price_text` (`str` -> `int`)<br>- `rating_text` (`str` -> `float`)<br>- `sold_text` (`str` -> `int`) | Thêm sản phẩm vào cuối danh sách với mã tự sinh tiếp theo (`TK07`, `TK08`, ...) và in: `Đã đăng bán <mã>` | - Tên rỗng / chỉ khoảng trắng: `Lỗi: Tên sản phẩm không được để trống`<br>- Giá không phải số nguyên hoặc ngoài `[1, 100000]`: `Lỗi: Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)`<br>- Đánh giá sai định dạng `X.Y` hoặc ngoài `[1.0, 5.0]`: `Lỗi: Đánh giá phải có dạng X.Y từ 1.0 đến 5.0`<br>- Số đã bán không phải số nguyên hoặc `< 0`: `Lỗi: Số đã bán phải là số nguyên không âm` |
| **4. Thoát & Nhập menu sai** | Lựa chọn menu (`str` ép sang `int`) | Nhập `4`: in `Tạm biệt!` và kết thúc vòng lặp chương trình | - Nhập số ngoài `1-4` hoặc nhập chữ/ký tự không phải số: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách sản phẩm mẫu: `product = make_products()` (6 sản phẩm `TK01` đến `TK06`).
2. Bắt đầu vòng lặp vô hạn `while True`:
   - Gọi `show_menu()` để in menu 4 chức năng.
   - Đọc lựa chọn từ bàn phím và ép kiểu `int` trong khối `try ... except ValueError`.
   - Nếu ép kiểu lỗi hoặc giá trị ngoài `1..4`: in `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."` rồi quay lại menu.
   - Dùng `match choice:` để điều hướng:
     - **`case 1`:** Gọi `show_lst(product)` -> `show_rows(product)` in danh sách gốc.
     - **`case 2`:** Gọi `sort_crit(product)`:
       - Nhập chuỗi tiêu chí `crit_str`.
       - Trong `try`: gọi `parse_criteria(crit_str)` -> in `"Sắp xếp theo:"` nối bằng `" > "` -> gọi `show_rows(sort_products(product, data))`.
       - Bắt `ValueError` -> in `f"Lỗi: {a}"`.
     - **`case 3`:** Gọi `add_new(product)`:
       - Lần lượt nhập `name`, `price`, `rating`, `sold`.
       - Trong `try`: gọi `add_product(product, name, price, rating, sold)` -> in `f"Đã đăng bán {data}"`.
       - Bắt `ValueError` -> in `f"Lỗi: {a}"`.
     - **`case 4`:** In `"Tạm biệt!"` và `break` thoát chương trình.

## 3. Xếp nhiều lượt và tính ổn định: chạy tay

### Vì sao phải xếp từ tiêu chí phụ nhất tới tiêu chí chính?
Hàm `sorted()` của Python (sử dụng thuật toán Timsort) có **tính ổn định (stable)**: khi hai phần tử có cùng giá trị ở khóa `key` đang xét, thứ tự tương đối của chúng **được giữ nguyên** như trước khi sắp xếp.
- Do đó, khi xếp **từ tiêu chí phụ nhất lên tiêu chí chính**, lượt xếp sau (tiêu chí quan trọng hơn) sẽ ưu tiên xếp lại toàn bộ theo tiêu chí mới; đồng thời đối với các phần tử **bằng nhau ở tiêu chí chính**, tính ổn định sẽ bảo toàn nguyên vẹn thứ tự đã được xếp ở tiêu chí phụ (và nếu vẫn bằng nhau thì bảo toàn thứ tự đăng bán ban đầu).
- Ngược lại, nếu xếp tiêu chí chính trước rồi mới xếp tiêu chí phụ, lượt sau sẽ phá vỡ thứ tự của tiêu chí chính.

### Chạy tay `"giá tăng, đánh giá giảm"` trên 6 sản phẩm mẫu

**Ban đầu (thứ tự đăng bán):**
- `TK01`: giá `890`, đánh giá `4.8`
- `TK02`: giá `590`, đánh giá `4.8`
- `TK03`: giá `350`, đánh giá `4.6`
- `TK04`: giá `590`, đánh giá `4.7`
- `TK05`: giá `1290`, đánh giá `4.8`
- `TK06`: giá `350`, đánh giá `4.6`

-> Thứ tự mã: `["TK01", "TK02", "TK03", "TK04", "TK05", "TK06"]`

**Lượt 1 — Xếp tiêu chí phụ: `đánh giá giảm` (`reverse=True`)**
- Nhóm `4.8` (giữ thứ tự đăng bán): `TK01`, `TK02`, `TK05`
- Nhóm `4.7`: `TK04`
- Nhóm `4.6` (giữ thứ tự đăng bán): `TK03`, `TK06`

-> Thứ tự mã sau Lượt 1: `["TK01", "TK02", "TK05", "TK04", "TK03", "TK06"]`

**Lượt 2 — Xếp tiêu chí chính: `giá tăng` (`reverse=False`)**
- Nhóm `350` (từ Lượt 1: `TK03` trước `TK06`): `TK03`, `TK06`
- Nhóm `590` (từ Lượt 1: `TK02` (4.8) trước `TK04` (4.7)): `TK02`, `TK04`
- Nhóm `890`: `TK01`
- Nhóm `1290`: `TK05`

-> **Kết quả cuối cùng:** `["TK03", "TK06", "TK02", "TK04", "TK01", "TK05"]`

## 4. So với khóa tuple; Big-O

### So sánh với một lần `sorted` dùng khóa tuple
- **Khi nào viết được khóa tuple:** Viết được dễ dàng khi số lượng tiêu chí và chiều sắp xếp **cố định** ngay lúc lập trình (ví dụ `key=lambda p: (p[2], -p[3])`), và với các trường giảm dần là **kiểu số** (vì có thể đảo dấu `-`).
- **Vì sao bộ lọc này chọn xếp nhiều lượt:**
  - Người dùng được tự do kết hợp **tùy ý số lượng, thứ tự và chiều** các tiêu chí khi chạy chương trình, không thể viết sẵn một hàm khóa cho mọi tổ hợp.
  - Cách xếp nhiều lượt dùng `reverse=True/False` nên hỗ trợ tự nhiên chiều giảm dần cho **mọi kiểu dữ liệu** (kể cả chuỗi ký tự như `tên`, vốn không thể dùng toán tử `-` để đảo chiều như số).
  - Code đơn giản, dễ mở rộng khi thêm trường mới vào `FIELDS` và `ALLOWED`.

### Độ phức tạp thời gian (Big-O)
Gọi $n$ là số sản phẩm, $c$ là số tiêu chí ($c \le 4$):
- Mỗi lượt `sorted()` của Python mất thời gian $O(n \log n)$ và bộ nhớ phụ $O(n)$.
- Thực hiện $c$ lượt liên tiếp => **Tổng độ phức tạp thời gian: $O(c \cdot n \log n)$** (với $n = 20{,}000$, $c = 3$ vẫn chạy rất nhanh, dưới 2 giây).
- Độ phức tạp bộ nhớ phụ: **$O(n)$** (do `products.copy()` và `sorted()` tạo danh sách mới, không sửa danh sách gốc).

## 5. Lưu đồ đọc chuỗi tiêu chí

Lưu đồ hàm `parse_criteria(text)` (đúng thứ tự kiểm tra lỗi theo từng tiêu chí xuất hiện):

```mermaid
flowchart TD
    A([Bắt đầu: parse_criteria]) --> B["Khởi tạo lst = [], seen = set()<br/>Tách text bằng dấu phẩy ','"]
    B --> C{Còn phần tử raw?}
    C -- Có --> D["Chuẩn hóa: i = ' '.join(raw.split()).lower()"]
    D --> E{"i == '' ?"}
    E -- Có --> C
    E -- Không --> F{"i in ALLOWED ?"}
    F -- Không --> E1["raise ValueError:<br/>'Tiêu chí không hợp lệ: {i}'"]
    F -- Có --> G{"i in lst ?"}
    G -- Có --> E2["raise ValueError:<br/>'Tiêu chí bị lặp: {i}'"]
    G -- Không --> H["Tách tên trường: field = i.rsplit(' ', 1)[0]"]
    H --> I{"field in seen ?"}
    I -- Có --> E3["raise ValueError:<br/>'Tiêu chí mâu thuẫn: {i}'"]
    I -- Không --> J["seen.add(field)<br/>lst.append(i)"]
    J --> C
    C -- Không --> K{"lst rỗng ?"}
    K -- Có --> E4["raise ValueError:<br/>'Cần ít nhất một tiêu chí'"]
    K -- Không --> L([Trả về lst])
```