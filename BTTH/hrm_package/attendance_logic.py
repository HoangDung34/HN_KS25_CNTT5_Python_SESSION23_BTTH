def clock_in(list):
    emp_id = input("Nhập mã nhân viên: ").strip().upper()

    for employee in list:
        if employee["id"] == emp_id:
            print("Mã nhân viên đã tồn tại")
            return

    name = input("Nhập tên nhân viên: ").strip().title()

    start_time = input("Nhập giờ vào (HH:MM): ")

    list.append({"id": emp_id, "name": name, "times": (start_time, None)})

    print(f"Đã ghi nhận {emp_id}")

def clock_out(list_emp):
    emp_id_02 = input("Nhập mã nhân viên: ").strip().upper()
    flag = False

    for employee in list_emp:
        if employee["id"] == emp_id_02:
            flag = True

    if flag is False:
        print("không tìm thấy nhân viên")
        return

    end_time = input("Nhập giờ ra: ")

    for employee in list_emp:
        if employee["id"] == emp_id_02:
            old_clock_in = (employee["times"][0])
            employee["times"] = (old_clock_in, end_time)
            print("Chấm công ra thành công")
            return