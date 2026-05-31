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

while True : 
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Mời bạn chọn (1-5): ")

    match choice:
        case "1" :
            if len(product_list) <= 0 :
                print("\nDanh sách sản phẩm hiện đang trống")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    print(
                            f"{index}. Mã SP: {product['product_id']} | "
                            f"Tên: {product['product_name']} | "
                            f"Giá: {product['price']} | "
                            f"Số lượng: {product['quantity']}"
                        )
            
        case "2":
            print()
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ")
            price = input("Nhập giá sản phẩm: ")
            quantity = input("Nhập số lượng sản phẩm: ")

            found = False
            
            for product in product_list:
                if product["product_id"] == product_id:
                    found = True
                    break

            if found:
                print("\nMã sản phẩm đã tồn tại!")
                continue

            if not price.isdigit() or int(price) < 0 :
                print("\nGiá sản phẩm không hợp lệ!")
                continue

            if not quantity.isdigit() or int(quantity) < 0:
                print("\nSố lượng sản phẩm không hợp lệ!")
                continue

            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": int(price),
                "quantity": int(quantity)
            }

            product_list_new = product_list.append(new_product)
            print("\nThêm sản phẩm thành công!")

        case "3":
            product_id = input("\nNhập mã sản phẩm cần cập nhật: ").strip().upper()

            found = False
            for product in product_list:
                if product["product_id"] == product_id:
                    found = True
                    new_name = input("Nhập tên sản phẩm: ")

                    new_price = input("Nhập giá sản phẩm: ")
                    if not new_price.isdigit() or int(new_price) < 0 :
                        print("\nGiá sản phẩm không hợp lệ!")
                        break

                    new_quantity = input("Nhập số lượng tồn kho: ")
                    if not new_quantity.isdigit() or int(new_quantity) < 0:
                        print("\nSố lượng sản phẩm không hợp lệ!")
                        break


                    product["product_name"] = new_name
                    product["price"] = int(new_price)
                    product["quantity"] = int(new_quantity)

                    print("\nCập nhật sản phẩm thành công")

                    break

            if not found:
                print("\nKhông tìm thấy mã sản phẩm cần cập nhật!")

        case "4":
            product_id_delete = input("\nNhập mã sản phẩm cần xóa: ").strip().upper()

            found = False
            for product in product_list:
                if product["product_id"] == product_id_delete:
                    product_list.remove(product)
                    found = True
                    print("\nXóa sản phẩm thành công!")
                    break
                
            if not found:
                print("\nKhông tìm thấy mã sản phẩm cần xóa!")

        case "5":
            print("\nYody Cảm Ơn!")
            break
        case _ :
            print("\nLựa chọn không hợp lệ, Vui lọng chọn lại")
                 

                


