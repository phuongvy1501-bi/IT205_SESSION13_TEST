staff_list = []
current_id = 101

while True:
    print("\n===== QUẢN LÝ NHÂN SỰ - STAFF MANAGER =====")
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Xóa nhân viên khỏi hệ thống")
    print("4. Thoát chương trình")
    print("===========================================")

    raw_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if not raw_choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")
        continue

    menu_choice = int(raw_choice)
    if menu_choice < 1 or menu_choice > 4:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")
        continue

    if menu_choice == 1:
        while True:
            name_input = input("Nhập tên nhân viên: ").strip()
            if name_input != "":
                break
            print("Tên nhân viên không được để trống! Vui lòng nhập lại.")

        while True:
            try:
                salary_input = float(input("Nhập mức lương: "))
                if salary_input > 0:
                    break
                print("Mức lương phải là số dương (> 0)! Vui lòng nhập lại.")
            except ValueError:
                print("Mức lương không hợp lệ (phải là một số)! Vui lòng nhập lại.")

        new_employee = {
            "id": current_id,
            "name": name_input,
            "salary": salary_input
        }
        staff_list.append(new_employee)
        print(f"Thêm nhân viên thành công! ID: {current_id}")
        current_id += 1

    elif menu_choice == 2:
        if len(staff_list) == 0:
            print("Chưa có dữ liệu nhân sự!")
        else:
            print("\nID   | TÊN NHÂN VIÊN | MỨC LƯƠNG")
            for employee in staff_list:
                print(f"{employee['id']:<5}| {employee['name']:<14}| {employee['salary']}")

    elif menu_choice == 3:
        if len(staff_list) == 0:
            print("Chưa có dữ liệu nhân sự trong hệ thống để tiến hành xóa!")
            continue

        delete_id_raw = input("Nhập ID nhân viên cần xóa: ").strip()
        if not delete_id_raw.isdigit():
            print("ID nhân viên phải là một số nguyên dương!")
            continue

        target_id = int(delete_id_raw)
        is_found = False

        for employee in staff_list:
            if employee["id"] == target_id:
                staff_list.remove(employee)
                print(f"Đã xóa nhân viên ID {target_id} thành công!")
                is_found = True
                break

        if not is_found:
            print("Không tìm thấy nhân viên để xóa!")

    elif menu_choice == 4:
        print("Thoát chương trình.")
        break