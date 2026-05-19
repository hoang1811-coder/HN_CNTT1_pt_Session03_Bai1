# Biến total_budget bị gán lại (=) trong mỗi vòng lặp thay vì cộng dồn (+=),
#  nên chỉ lưu lương của nhân viên cuối cùng

# code đã sửa
total_budget = 0

# Nhập lương của 3 nhân viên
for i in range(3):
    salary = int(input(f"Nhập lương nhân viên {i+1}: "))
    
    # Cộng dồn vào tổng quỹ lương
    total_budget += salary

# In kết quả
print("Tổng quỹ lương =", total_budget, "VNĐ")