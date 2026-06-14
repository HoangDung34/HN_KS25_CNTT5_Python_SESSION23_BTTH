def display_records(attendance_book):
    print("--- BẢNG CHẤM CÔNG ---")

    print(f"{'Mã NV':<6} | {'Tên Nhân Viên':<30} | {'Giờ Vào':<10} | {'Giờ Ra'}")

    print("------------------------------------------------------------------------------------")

    for employee in attendance_book:
        clock_in = employee["times"][0]

        if employee["times"][1] is None:
            clock_out = "[Đang làm việc]"
        else:
            clock_out = employee["times"][1]
        print(f"{employee['id']:<6} | {employee['name']:<30} | {clock_in:<10} | {clock_out}")

    print("------------------------------------------------------------------------------------")
