# do biến total_budget được khai báo bên trong vòng lặp nên mỗi lần lặp giá trị sẽ đc reset lại về 0 => chỉ lưu giá trị cuối 
# => biến dùng để cộng dồn lại thì phải khia báo ngoài vòng lặp 

# code 

print("=== PHAN MEM TINH TONG QUY LUONG ===")

total_budget = 0

for employee_number in range(1, 4):
    print(f"\nDang xu ly nhan vien so {employee_number}")
    salary = int(input("Nhap muc luong (VND): "))
    total_budget = total_budget + salary
print("\n=> KET QUA: TONG NGAN SACH CAN CHUAN BI LA:",total_budget, "VND")