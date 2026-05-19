import datetime

print("=== HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN - SỨC KHỎE VÀNG ===")

# 1. Giao diện dòng lệnh nhập liệu
ten = input("Nhập họ và tên bệnh nhân: ")
nam_sinh_input = input("Nhập năm sinh của bệnh nhân: ")

# Xử lý ngoại lệ (Tránh lỗi sập chương trình nếu nhập chữ vào ô năm sinh)
if not nam_sinh_input.lstrip('-').isdigit(): 
    print("\nLỖI TỚI TỪ BÀN PHÍM: Năm sinh phải là một số nguyên!")
else:
    nam_sinh = int(nam_sinh_input)
    
    # Lấy năm hiện tại và tự động tính tuổi
    nam_hien_tai = datetime.datetime.now().year
    tuoi = nam_hien_tai - nam_sinh

    # 2. Kiểm tra dữ liệu rác & Bẫy logic (Data Validation)
    if not ten.strip():
        # Bẫy 1: Tên bỏ trống hoặc toàn dấu cách
        print("\nLỖI: Tên không hợp lệ! Vui lòng không để trống hoặc chỉ nhập khoảng trắng.")
    elif tuoi < 0 or tuoi > 150:
        # Bẫy 2: Tuổi phi logic (ví dụ: nhập năm sinh là 3000 -> tuổi âm, hoặc 1800 -> tuổi quá lớn)
        print(f"\nLỖI: Năm sinh ({nam_sinh}) không hợp lệ! Tuổi tính ra ({tuoi}) nằm ngoài phạm vi con người (0-150)!")
    
    # 3. Xử lý nghiệp vụ phân luồng (Chỉ chạy khi dữ liệu đã sạch)
    else:
        if tuoi < 6:
            phan_luong = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
        elif tuoi >= 80:
            phan_luong = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
        else:
            phan_luong = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
            
        # 4. In Phiếu khám bệnh điện tử
        print("\n" + "-"*40)
        print("        PHIẾU KHÁM BỆNH ĐIỆN TỬ")
        print("-" * 40)
        print(f"Họ và tên: {ten.strip().title()}") 
        print(f"Năm sinh : {nam_sinh} (Tuổi hiện tại: {tuoi})")
        print(f"Kết quả  : {phan_luong}")
        print("-" * 40)