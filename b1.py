print("—— PHAN MEM TINH TONG QUY LUONG ——")

# LOI LOGIC KINH DIEN:
# Trong code cu, bien total_budget duoc khoi tao ben trong vong lap.
# Moi lan lap no lai = 0 nen chi giu lai gia tri cuoi cung.
# Ket qua chi bang luong cua nhan vien cuoi.

# SUA LOI:
# Dat bien total_budget ben ngoai vong lap, chi khoi tao 1 lan duy nhat.
# Sau do cong don qua tung vong lap.

# Khoi tao hop tong tien truoc vong lap
total_budget = 0

# Vong lap chay 3 lan de nhap luong cho 3 nhan vien
for employee_number in range(1, 4):
    print("Dang xu ly nhan vien so", employee_number)
    
    # Nhap muc luong
    salary = int(input(" Nhap muc luong (VND): "))
    
    # Cong don vao tong ngan sach
    total_budget = total_budget + salary

# Sau khi nhap xong ca 3 nguoi, in tong tien ra man hinh
print("⇒ KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND")
