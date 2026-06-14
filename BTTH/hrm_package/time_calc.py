from datetime import datetime as dt

def evaluate_flex_time(list):
    limit = dt.strptime("10:00", "%H:%M")

    for employee in list:
        clock_in = dt.strptime(employee["times"][0], "%H:%M")
        
        clock_out =  dt.strptime(employee["times"][1], "%H:%M")

        if clock_out is None:
            print(f"{employee['id']} - Chưa chấm công ra")
            continue


        worked = (clock_out - clock_in).seconds / 3600

        if clock_in > limit:
            print(f"{employee['id']} - Vi phạm: Đến muộn quá 90 phút")
        elif worked < 9:
            print(f"{employee['id']} - Vi phạm: Chưa đủ 9 tiếng")
        else:
            print(f"{employee['id']} - Hợp lệ: Hoàn thành ca làm việc")