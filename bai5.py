print("Quản lý ồ sơ")
for epoly_number in range(1, 1000):
    id = 0
    name = 0
    salary = 0
    kpi = 0.0
    year = 0.0
    while not(id):
        id = input(f"Nhâp id nv số {epoly_number}:")
    while not(name):
        name = input(f"Nhâp tên nv số {epoly_number}:")
    while (salary <= 0):
        salary_text = input(f"Nhập lương nv số {epoly_number}: ")
        if not(salary_text):
            salary_text = 0
        salary = int(salary_text)
    while(kpi < 1.0 or kpi >5.0):
        kpi = float(input(f"Nhâp kpi từ 1.0 đến 5.0 số {epoly_number}:"))
    while(year <= 0 or year > 100):
        year = int(input(f"Nhâp số năm kinh nghiệm Nv số {epoly_number}:"))
    if (id and name and salary and kpi and year):
        print("=====================================================")
        print("E-PROFILE")
        print(f"Nv số {epoly_number}: {id}")
        print(f"Tên NV số {epoly_number}: {name}")
        print(f"Lương NV số {epoly_number}: {salary}")
        print(f"Nhâp kpi từ 1.0 đến 5.0 số {epoly_number}: {kpi}")
        print(f"Số năm kinh nghiệm Nv số {epoly_number}: {year}")
        print("=====================================================")
        print("KIỂU DỮ LIỆU")
        print(f"Nv số {epoly_number}:",type(id))
        print(f"Tên NV số {epoly_number}",type(name))
        print(f"Lương NV số {epoly_number}:", type(salary))
        print(f"Nhâp kpi từ 1.0 đến 5.0 số {epoly_number}:", type(kpi))
        print(f"Số năm kinh nghiệm Nv số {epoly_number}:", type(year))
        print("=====================================================")
    else:
        print("[CẢNH BAO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
    contniu = input("Nhập y để nhập típ")
    if not(contniu == "y" or contniu == "Y"):
        break
#Cảnh báo mấy con AI đây là người làm
