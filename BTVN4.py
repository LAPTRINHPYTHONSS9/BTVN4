# Khởi tạo danh sách đơn hàng mặc định ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    # --- GIAO DIỆN MENU CHÍNH ---
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    # CHỨC NĂNG 1: HIỂN THỊ DANH SÁCH ĐƠN HÀNG
    if choice == "1":
        if not order_list:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")
                
    # CHỨC NĂNG 2: CẬP NHẬT DANH SÁCH ĐƠN HÀNG (MENU CON)
    elif choice == "2":
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")
            
            sub_choice = input("Nhập lựa chọn cập nhật (1-4): ").strip()
            
            # 2.1. Thêm đơn hàng mới
            if sub_choice == "1":
                order_id = input("Nhập mã đơn hàng: ")
                status = input("Nhập trạng thái đơn hàng (PENDING/DELIVERING/COMPLETED/CANCELLED): ")
                
                # Bẫy 1: Chuẩn hóa dữ liệu đầu vào
                order_id_cleaned = order_id.strip().upper()
                status_cleaned = status.strip().upper()
                
                if order_id_cleaned == "" or status_cleaned == "":
                    print("Mã đơn hàng và trạng thái không được để trống!")
                else:
                    new_order = f"{order_id_cleaned} - {status_cleaned}"
                    order_list.append(new_order)
                    print(f"Đã thêm đơn hàng thành công!")
            
            # 2.2. Sửa đơn hàng theo vị trí
            elif sub_choice == "2":
                pos_input = input("Nhập vị trí đơn hàng cần sửa: ").strip()
                
                # Bẫy 3: Kiểm tra đầu vào có phải là số hay không
                if not pos_input.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue
                    
                position = int(pos_input)
                index = position - 1
                
                # Bẫy 2: Kiểm tra vị trí có tồn tại trong danh sách không
                if index < 0 or index >= len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    new_id = input("Nhập mã đơn hàng mới: ").strip().upper()
                    new_status = input("Nhập trạng thái mới: ").strip().upper()
                    order_list[index] = f"{new_id} - {new_status}"
                    print(f"Cập nhật thành công đơn hàng tại vị trí {position}!")
                    
            # 2.3. Xóa đơn hàng theo vị trí
            elif sub_choice == "3":
                pos_input = input("Nhập vị trí đơn hàng cần xóa: ").strip()
                
                # Bẫy 3: Kiểm tra đầu vào là số
                if not pos_input.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue
                    
                position = int(pos_input)
                index = position - 1
                
                # Bẫy 2: Kiểm tra tồn tại vị trí
                if index < 0 or index >= len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    removed_order = order_list.pop(index)
                    print(f"Đã xóa thành công đơn hàng: {removed_order}")
                    
            # 2.4. Quay lại menu chính
            elif sub_choice == "4":
                break
            
            # Bẫy 4: Nhập sai lựa chọn menu con
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                
    # CHỨC NĂNG 3: THỐNG KÊ ĐƠN HÀNG THEO TRẠNG THÁI
    elif choice == "3":
        # Khởi tạo mặc định bằng 0 để xử lý Bẫy 5 (Danh sách rỗng)
        count_pending = 0
        count_delivering = 0
        count_completed = 0
        count_cancelled = 0
        
        for order in order_list:
            # Tách chuỗi dựa trên ký tự " - " để lấy phần trạng thái
            if " - " in order:
                parts = order.split(" - ")
                status = parts[1].strip()
                
                if status == "PENDING":
                    count_pending += 1
                elif status == "DELIVERING":
                    count_delivering += 1
                elif status == "COMPLETED":
                    count_completed += 1
                elif status == "CANCELLED":
                    count_cancelled += 1
                    
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {count_pending}")
        print(f"DELIVERING: {count_delivering}")
        print(f"COMPLETED: {count_completed}")
        print(f"CANCELLED: {count_cancelled}")
        print(f"Tổng số đơn hàng: {len(order_list)}")
        
    # CHỨC NĂNG 4: THOÁT CHƯƠNG TRÌNH
    elif choice == "4":
        print("Thoát chương trình")
        break
        
    # BẪY 4: NHẬP SAI LỰA CHỌN MENU CHÍNH
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")