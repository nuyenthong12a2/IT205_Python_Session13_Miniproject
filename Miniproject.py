parking_lot = []
id_counter = 1 

PRICE_MOTO = 5000 
PRICE_CAR = 15000 

while True:
   
    print("\n=========================================================")
    print("        QUẢN LÝ BÃI ĐỖ XE  - SMART PARKING               ")
    print("=========================================================") 
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Xử lý xe ra & Tính phí)")
    print("5. Thoát chương trình")
    print("=========================================================")  
    
    choice_input = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
   
    if (not choice_input) or (choice_input not in ["1", "2", "3", "4", "5"]):
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue 
    
  
    if choice_input == "1":
       
        while True:
            plate = input("Nhập biển số: ").strip().upper()
            
            if not plate:
                print("[Lỗi]: Biển số xe không được để trống. Vui lòng nhập lại.")
                continue 
            
          
            is_duplicate = False 
            for vehicle in parking_lot:
                if vehicle['plate'] == plate:
                    is_duplicate = True 
                    break 
            
            if is_duplicate:
                print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                continue
            break 
                
        
        while True:
            type_input = input("Chọn loại xe (1: Xe máy, 2: Ô tô): ").strip()
            
            
            if type_input != '1' and type_input != '2':
                print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                continue
            v_type = int(type_input)
            break 
        
    
        while True:
            entry_input = input("Nhập giờ vào bãi (0-23): ").strip()
            if not entry_input:
                print("[Lỗi]: Giờ vào bãi không được để trống.")
                continue
                
   
            is_valid_hour = True
            for char in entry_input:
                if char < '0' or char > '9':
                    is_valid_hour = False
                    break
            if not is_valid_hour:
                print("[Lỗi]: Định dạng giờ sai. Vui lòng nhập lại bằng số nguyên.")
                continue
                
            entry_time = int(entry_input)
            if entry_time < 0 or entry_time > 23:
                print("[Lỗi]: Giờ vào phải nằm trong phạm vi từ 0 đến 23 giờ.")
                continue
            break
            
       
        new_vehicle = {
            'id': id_counter,
            'plate': plate,
            'type': v_type,
            'entry_time': entry_time
        }
        parking_lot.append(new_vehicle)
        print(f"[Thành công]: Xe [{plate}] đã được đăng ký vào bãi")
        id_counter += 1 
        
   
    elif choice_input == "2":
  
        if len(parking_lot) == 0:
            print("[Thông báo: Bãi xe hiện đang trống!]")
        else:
            print(f"\n{'ID':<5} | {'Biển số xe':<15} | {'Loại xe':<10} | {'Giờ vào'}")
            print("-" * 50) 
            for vehicle in parking_lot:
                type_name = "Xe máy" if vehicle['type'] == 1 else "Ô tô"  
                print(f"{vehicle['id']:<5} | {vehicle['plate']:<15} | {type_name:<10} | {vehicle['entry_time']}")
                
 
    elif choice_input == "3":
  
        if len(parking_lot) == 0:
            print("[Thông báo: Bãi xe hiện đang trống!]")
            continue
            
        search_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
        if not search_plate:
            print("[Lỗi]: Nội dung tìm kiếm không được phép bỏ trống.")
            continue
            
        found_vehicle = None
        for vehicle in parking_lot:
            if vehicle['plate'] == search_plate:
                found_vehicle = vehicle
                break 
                
        
        if found_vehicle is not None:
            print(f"Thông tin chi tiết: {found_vehicle}")
        else:
            print(f"[Lỗi]: Không tìm thấy biển số {search_plate} trong hệ thống!")
            

    elif choice_input == "4":
        if len(parking_lot) == 0:
            print("[Thông báo: Bãi xe hiện đang trống!]")
            continue
            
        checkout_plate = input("Nhập biển số xe cần ra: ").strip().upper()
        if not checkout_plate:
            print("[Lỗi]: Trường biển số xuất bãi không được để trống.")
            continue 
        
        target_index = -1
        for i in range(len(parking_lot)):
            if parking_lot[i]['plate'] == checkout_plate:
                target_index = i 
                break 
        
        
        if target_index == -1:
            print(f"[Lỗi]: Không tìm thấy biển số {checkout_plate} trong hệ thống!")
            continue
        
        target_vehicle = parking_lot[target_index] 
        
      
        while True:
            exit_input = input("Nhập giờ ra: ").strip()
            if not exit_input:
                print("[Lỗi]: Giờ ra khỏi bãi bắt buộc phải nhập dữ liệu.")
                continue
                
            is_valid_exit = True
            for char in exit_input:
                if char < '0' or char > '9':
                    is_valid_exit = False
                    break
            if not is_valid_exit:
                print("[Lỗi]: Định dạng giờ ra sai. Vui lòng nhập lại bằng ký tự số.")
                continue
                
            exit_time = int(exit_input)
            if exit_time < 0 or exit_time > 23:
                print("[Lỗi]: Giờ ra phải từ 0 đến 23 giờ.")
                continue 
            
         
            if exit_time < target_vehicle['entry_time']:
                print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                continue
            break 
        
        
        duration = exit_time - target_vehicle['entry_time'] 
        if duration == 0:
            duration = 1 
            
        unit_price = PRICE_MOTO if target_vehicle['type'] == 1 else PRICE_CAR
        total_fee = duration * unit_price 
        

        print(f"Tổng phí phải trả: {total_fee} VNĐ")
        print(f"[Thành công]: Đã xóa xe ID {target_vehicle['id']} thành công!")
        
        
        parking_lot.pop(target_index)
        
   
    elif choice_input == "5":
        print("\n[Hệ thống]: Đang tiến hành đóng cơ sở dữ liệu bãi xe và tắt chương trình.")
        print("Cảm ơn bạn đã sử dụng dịch vụ! Hẹn gặp lại.")
        break 