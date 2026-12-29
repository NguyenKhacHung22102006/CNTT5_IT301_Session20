"""Chương trình menu dòng lệnh tra cứu kho trang sức PNJ. Chạy: python main.py"""
from kho_trang_suc import make_stock, check_code, find_item, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    stock = make_stock()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            for position, (code, name) in enumerate(stock):
                print("%d. %s | %s" % (position, code, name))
        elif choice == "2":
            raw_code = input("Mã sản phẩm: ")
            try:
                code = check_code(raw_code)
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue

            position, steps = find_item(stock, code)
            if position is None:
                print("Không có %s (%d lần xét)" % (code, steps))
            else:
                name = stock[position][1]
                step_word = "lần xét" if steps == 1 else "lần xét"
                print("Tìm thấy %s | %s ở vị trí %d (%d %s)" % (code, name, position, steps, step_word))
        elif choice == "3":
            raw_code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            try:
                code, position = add_item(stock, raw_code, name)
                print("Đã thêm %s ở vị trí %d" % (code, position))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            print("Kho có %d sản phẩm. Tạm biệt!" % len(stock))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
