from datetime import datetime

now = datetime.now()

raw_input = "   nGuyen vaN aN  ;  2004   "

# Xử lý dữ liệu 1 lần
data = raw_input.split(";")

full_name = data[0].strip().title()

name_parts = full_name.split()

ho = name_parts[0]
ten_dem = name_parts[1]
ten_chinh = name_parts[-1]

birth_year = data[1].strip()

age = now.year - int(birth_year)

email = (
    ho[0] +
    ten_dem[0] +
    ten_chinh +
    "@company.com"
).lower()

code = ten_chinh.upper() + birth_year[-2:]

while True:

    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    if choice == 1:
        print("Chuỗi dữ liệu gốc:")
        print(raw_input)

    elif choice == 2:
        print("Họ và tên:", full_name)
        print("Tuổi:", age)

    elif choice == 3:
        print("====== THẺ THÀNH VIÊN ======")
        print("Họ và tên:", full_name)
        print("Mã ID:", code)
        print("Email:", email)

    elif choice == 4:
        print("Đã thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ!")