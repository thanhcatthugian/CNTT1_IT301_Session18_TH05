"""Bộ lọc "Sắp xếp theo" nhiều tiêu chí trên trang tìm kiếm của Tiki: xếp nhiều lượt nhờ tính ổn định của sorted."""

FIELDS = {"giá": 2, "đánh giá": 3, "đã bán": 4, "tên": 1}
ALLOWED = ("giá tăng", "giá giảm", "đánh giá giảm", "đã bán giảm", "tên tăng")


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng), đánh giá, đã bán] theo thứ tự đăng bán."""
    return [["TK01", "Tai nghe Sony", 890, 4.8, 1200], ["TK02", "Sạc dự phòng Anker", 590, 4.8, 3500],
            ["TK03", "Bình giữ nhiệt Lock&Lock", 350, 4.6, 3500], ["TK04", "Chuột Logitech", 590, 4.7, 2100],
            ["TK05", "Bàn phím Akko", 1290, 4.8, 900], ["TK06", "Đèn bàn Xiaomi", 350, 4.6, 1500]]


def parse_criteria(text):
    """Tách chuỗi tiêu chí cách nhau bằng dấu phẩy (bỏ khoảng trắng, không phân biệt hoa thường, bỏ phần rỗng).

    Trả list tiêu chí theo thứ tự ưu tiên (đầu list là tiêu chí chính). Kiểm tra theo thứ tự xuất hiện:
    tiêu chí ngoài ALLOWED, tiêu chí lặp, hai chiều của cùng một trường (mâu thuẫn); cuối cùng list rỗng.
    """
    lst = []
    seen = set()
    text = text.split(",")
    for i in text:
        i = " ".join(i.split()).lower()
        if i=="":
            continue
        if i not in ALLOWED:
            raise ValueError(f"Tiêu chí không hợp lệ: {i}")
        if i in lst:
            raise ValueError(f"Tiêu chí bị lặp: {i}")
        field = i.rsplit(" ",1)[0]
        if field in seen:
            raise ValueError(f"Tiêu chí mâu thuẫn: {i}")
        else:    
            seen.add(field)
        lst.append(i)
    if not lst:
        raise ValueError("Cần ít nhất một tiêu chí")
    return lst
    


def sort_products(products, criteria):
    """List MỚI xếp theo criteria (list đã kiểm tra); bằng nhau ở mọi tiêu chí thì giữ thứ tự đăng bán.

    Xếp nhiều lượt bằng sorted, mỗi lượt một trường, từ tiêu chí phụ nhất tới tiêu chí chính; không sửa products.
    """
    prod = products.copy()
    for i in range(len(criteria)-1,-1,-1):
        field,command = criteria[i].rsplit(" ",1)
        if command == "giảm":
            prod = sorted(prod,key = lambda x:x[FIELDS[field]],reverse=True)
        else:
            prod = sorted(prod,key=lambda x:x[FIELDS[field]])
    return prod



def add_product(products, name, price_text, rating_text, sold_text):
    """Thêm sản phẩm vào cuối với mã kế tiếp (TK07, TK08, ...); trả mã."""
    if len(products)==0:
        next_id = "TK01"
    else:
        last_num = products[-1][0]
        last_num = last_num[2:]
        last_num = int(last_num)
        next_id = f"TK{(last_num+1):02d}"
    name = name.strip()
    if name == "":
        raise ValueError("Tên sản phẩm không được để trống")
    try:
        price = int(price_text)
        if not(1<=price<=100000):
            raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")
    if len(rating_text)==3 and rating_text[1]=="." and rating_text[0].isdigit() and rating_text[2].isdigit():
        try:
            rating = float(rating_text)
            if not (1.0<=rating<=5.0):
                raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")
        except ValueError:
            raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")
    else:
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")
    try:
        sold = int(sold_text)
        if sold <0:
            raise ValueError("Số đã bán phải là số nguyên không âm")
    except ValueError:
        raise ValueError("Số đã bán phải là số nguyên không âm")
    products.append([next_id,name,price,rating,sold])
    return next_id
