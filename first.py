list_staff = []
while True:
    print("=" * 45)
    print("     QUẢN LÝ NHÂN SỰ - STAFF MANAGER     ")
    print("=" * 45)
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Tìm kiếm nhân viên (theo mã)")
    print("4. Xóa nhân viên khỏi hệ thống")
    print("5. Thoát chương trình")
    print("=" * 45)
    choice = int(input("Mời bạn nhập chức năng(1-5): "))
    match choice:
        case 1:
            staff_id = 100
            list = 1
            staff_name = input("Nhập tên nhân viên: ").strip()
            staff_salary = float(input("Nhập lương nhân viên: "))
            if staff_name == "":
                print("Tên nhân viên không được bỏ trống")
            if staff_salary < 0 or staff_salary == "":
                print("Lương nhân viên chưa đúng định dạng, Vui lòng nhập lại")
            for i in len(list_staff):
                staff_id += 1
            list_staff.append([staff_id,staff_name,staff_salary])
            print(f"Thêm nhân viên thành công! ID:{staff_id}")
        case 2:
            if list_staff == "":
                print("Chưa có dữ liệu nhân sự!")
            print(
                 f"{'ID':<6} | "
                f"{'Tên Nhân viên':<28} | "
                f"{'Mức Lương':<15} | "
            )
            print("-" * 90)
            for item in enumerate(list_staff, start = 1):
                staff_id = item[0]
                staff_name = item[1]
                staff_salary = item[2]
                print(
                    f"{'staff_id':<6} |"
                    f"{'staff_name':<28} |"
                    f"{'staff_salary':<15} |"
                )
        case 3:
            staff_id_search = int(input("Nhập mã nhân viên: "))
            if staff_id_search == list_staff[0]:
                print(f"id:{list_staff[0]}, name: {list_staff[1]}, salary: {list_staff[2]}")
            else:
                print(f"Không tìm thấy nhân viên có ID {staff_id_search}")
        case 4:
            staff_id_search = int(input("Nhập mã nhân viên: "))
            if staff_id_search == list_staff[0]:
                list_staff.pop[staff_id_search]
                print("Đã xóa nhân viên thành công!")
            else:
                print("không tìm thấy nhân viên")
        case 5:
            print("thoát chương trình!...")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")
