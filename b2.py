branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\n--- Nhập số lượng học viên cho Chi nhánh {branch} ---")
    
    # Bắt buộc đặt ở đây để mỗi chi nhánh được tính tổng riêng từ số 0
    total_students = 0
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
        
    # In trực tiếp tổng số học viên của chi nhánh vừa nhập xong
    print(f"==> Kết quả Chi nhánh {branch}: {total_students} học viên")