"""Chương trình menu dòng lệnh bộ lọc sắp xếp Tiki. Chạy: python main.py"""
from bo_loc import ALLOWED, make_products, parse_criteria, sort_products, add_product

def show_lst(product):
    show_rows(product)

def sort_crit(product):
    crit_str = input("Nhap vao mot chuoi tieu chi cach nhau dau phay: ")
    try:
        data = parse_criteria(crit_str)
        print(f"Sắp xếp theo:", " > ".join(data))
        show_rows(sort_products(product,data))
    except ValueError as a:
        print(f"Lỗi: {a}")

def add_new(product):
    name = input("Nhap ten san pham: ")
    price = input("Nhap gia san pham: ")
    rating = input("Nhap danh gia sna pham: ")
    sold = input("nhap so san pham da ban: ")
    try:
        data = add_product(product,name,price,rating,sold)
        print(f"Đã đăng bán {data}")
    except ValueError as a:
        print(f"Lỗi: {a}")


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - SẮP XẾP KẾT QUẢ TÌM KIẾM =====")
    print("1. Xem sản phẩm (thứ tự đăng bán)")
    print("2. Sắp xếp theo tiêu chí")
    print("3. Đăng bán sản phẩm")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. TK03 | Bình giữ nhiệt Lock&Lock | 350k | 4.6 sao | 3500 đã bán"."""
    for k, (code, name, price, rating, sold) in enumerate(rows, 1):
        print("%d. %s | %s | %dk | %.1f sao | %d đã bán" % (k, code, name, price, rating, sold))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    product = make_products()
    while True:
        show_menu()
        try:
            choice = int(input("Chọn chức năng (1-4): "))
            match choice:
                case 1:
                    show_lst(product)
                case 2:
                    sort_crit(product)
                case 3:
                    add_new(product)
                case 4:
                    print("Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
