# (1) Phân tích & Thiết kế giải pháp
# Input:
# - Lựa chọn menu (str)
# - Mã sản phẩm (str)
# - Tên sản phẩm (str)
# - Giá sản phẩm (số nguyên dương)
# - Số lượng sản phẩm (số nguyên dương)
#
# Output:
# - Danh sách sản phẩm
# - Thông báo thêm, cập nhật, xóa hoặc lỗi
#
# Giải pháp:
# - Dùng list chứa các dictionary để quản lý sản phẩm
# - Dùng strip() và upper() để chuẩn hóa mã sản phẩm
# - Dùng isdigit() để kiểm tra giá và số lượng
# - Dùng vòng lặp while để hiển thị menu liên tục
#
# Thuật toán:
# 1. Hiển thị menu
# 2. Nhận lựa chọn
# 3. Thực hiện chức năng tương ứng
# 4. Nếu chọn 5 thì thoát chương trình
# 5. Nếu nhập sai menu thì báo lỗi và tiếp tục

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                product = product_list[i]
                print(
                    f"{i+1}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        is_duplicate = False
        for product in product_list:
            if product["product_id"] == product_id:
                is_duplicate = True
                break

        if is_duplicate:
            print("Mã sản phẩm bị trùng")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()

        price = input("Nhập giá sản phẩm: ").strip()
        quantity = input("Nhập số lượng sản phẩm: ").strip()

        if not price.isdigit() or not quantity.isdigit():
            print("Giá/Số lượng không hợp lệ")
            continue

        price = int(price)
        quantity = int(quantity)

        if price <= 0 or quantity <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue

        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": price,
            "quantity": quantity
        }

        product_list.append(new_product)
        print("Thêm sản phẩm thành công")

    elif choice == "3":
        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        found_product = None

        for product in product_list:
            if product["product_id"] == product_id:
                found_product = product
                break

        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
            continue

        product_name = input("Nhập tên mới: ").strip()

        price = input("Nhập giá mới: ").strip()
        quantity = input("Nhập số lượng mới: ").strip()

        if not price.isdigit() or not quantity.isdigit():
            print("Giá/Số lượng không hợp lệ")
            continue

        price = int(price)
        quantity = int(quantity)

        if price <= 0 or quantity <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue

        found_product["product_name"] = product_name
        found_product["price"] = price
        found_product["quantity"] = quantity

        print("Cập nhật sản phẩm thành công")

    elif choice == "4":
        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found_product = None

        for product in product_list:
            if product["product_id"] == product_id:
                found_product = product
                break

        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần xoá!")
            continue

        product_list.remove(found_product)
        print("Xóa sản phẩm thành công")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")