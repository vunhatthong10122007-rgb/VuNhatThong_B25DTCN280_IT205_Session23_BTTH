from datetime import datetime


def evaluate_flex_time(attendance_book):
    print("\n--- KẾT QUẢ ĐÁNH GIÁ ---")

    latest_valid_time = datetime.strptime("10:00","%H:%M")

    for employee in attendance_book:

        clock_in, clock_out = employee["times"]

        if clock_out is None:
            print(f"{employee['id']} - Chưa hoàn thành chấm công.")
            continue

        clock_in_obj = datetime.strptime(clock_in,"%H:%M")

        clock_out_obj = datetime.strptime(clock_out,"%H:%M")

        if clock_in_obj > latest_valid_time:
            print(f"{employee['id']} - Vi phạm: Đến muộn quá 90 phút.")
            continue

        total_hours = (
            clock_out_obj - clock_in_obj
        ).total_seconds() / 3600

        if total_hours < 9:
            print(f"{employee['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"{employee['id']} - Hợp lệ: Hoàn thành ca làm việc.")