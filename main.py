cart_items = [
    {
        "id": "P001", 
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon", 
        "number": 2, 
        "price": 150000
    }
]

def format_currency(amount):
    return f"{amount:,.0f}đ".replace(",", ".")

while True:
    print("\n" + "="*60)
    print(f"{'SHOPEE CART MANAGEMENT SYSTEM':^60}")
    print("="*60)
    print(" [1] Xem chi tiết giỏ hàng & Tính tổng tiền")
    print(" [2] Thêm sản phẩm mới / Cộng dồn số lượng")
    print(" [3] Cập nhật số lượng của một sản phẩm")
    print(" [4] Xóa sản phẩm khỏi giỏ hàng")
    print(" [5] Thoát chương trình")
    print("="*60)
    
    user_choice = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    if user_choice not in ["1", "2", "3", "4", "5"]:
        print("Loi: Vui long nhap dung so tu 1 den 5!")
        continue
        
    if user_choice == "1":
        print("\n" + "-"*10 + " CHI TIẾT GIỎ HÀNG " + "-"*10)
        
        if not cart_items:
            print("Gio hang cua ban dang trong!")
            continue
            
        header = f"{'STT':<4} | {'Ma SP':<6} | {'Ten San Pham':<22} | {'SL':<3} | {'Don Gia':<13} | {'Thanh Tien':<13}"
        print(header)
        print("-" * len(header))
        
        total_quantity = 0
        total_amount = 0
        
        for index, item in enumerate(cart_items, start=1):
            subtotal = item["number"] * item["price"]
            total_quantity += item["number"]
            total_amount += subtotal
            
            print(f"{index:<4} | {item['id']:<6} | {item['name']:<22} | {item['number']:<3} | {format_currency(item['price']):<13} | {format_currency(subtotal):<13}")
            
        print("-" * len(header))
        print(f"-> Tong so luong san pham trong gio: {total_quantity}")
        print(f"-> TONG TIEN THANH TOAN: {format_currency(total_amount)}")
        
    elif user_choice == "2":
        print("\n--- THEM SAN PHAM VAO GIO HANG ---")
        product_id = input("Nhap ma san pham: ").strip().upper()
        if not product_id:
            print("Loi: Ma san pham khong duoc de trong.")
            continue
            
        product_name = input("Nhap ten san pham: ").strip()
        
        try:
            quantity = int(input("Nhap so luong: "))
            price = int(input("Nhap don gia (VND): "))
            
            if quantity <= 0 or price < 0:
                print("Loi: So luong phai lon hon 0 va Don gia phai tu 0 tro len!")
                continue
        except ValueError:
            print("Loi: So luong va Don gia phai la so nguyen hop le!")
            continue
            
        is_exist = False
        for item in cart_items:
            if item["id"] == product_id:
                item["number"] += quantity
                print(f"Thong bao: San pham [{product_id}] da ton tai. Da cong don them {quantity} san pham.")
                is_exist = True
                break
                
        if not is_exist:
            new_item = {
                "id": product_id,
                "name": product_name if product_name else "San pham chua dat ten",
                "number": quantity,
                "price": price
            }
            cart_items.append(new_item)
            print(f"Thanh cong: Da them moi san pham [{product_id}] vao gio hang.")

    elif user_choice == "3":
        print("\n--- CAP NHAT SO LUONG SAN PHAM ---")
        product_id = input("Nhap ma san pham can sua: ").strip().upper()
        
        try:
            new_quantity = int(input("Nhap so luong moi: "))
            if new_quantity <= 0:
                print("Loi: So luong cap nhat phai lon hon 0!")
                continue
        except ValueError:
            print("Loi: So luong phai la mot so nguyen hop le!")
            continue
            
        is_exist = False
        for item in cart_items:
            if item["id"] == product_id:
                item["number"] = new_quantity
                print(f"Thanh cong: Da cap nhat so luong san pham [{product_id}] thanh {new_quantity}.")
                is_exist = True
                break
                
        if not is_exist:
            print(f"Loi: Ma san pham [{product_id}] khong ton tai trong gio hang.")

    elif user_choice == "4":
        print("\n--- XOA SAN PHAM KHOI GIO HANG ---")
        product_id = input("Nhap ma san pham muon xoa: ").strip().upper()
        
        is_exist = False
        for item in cart_items:
            if item["id"] == product_id:
                cart_items.remove(item)
                print(f"Thanh cong: Da xoa hoan toan san pham [{product_id}] khoi gio hang.")
                is_exist = True
                break
                
        if not is_exist:
            print(f"Loi: Ma san pham [{product_id}] khong ton tai trong gio hang.")

    elif user_choice == "5":
        print("\nCam on ban da su dung Shopee Cart Management System. Hen gap lai!")
        break