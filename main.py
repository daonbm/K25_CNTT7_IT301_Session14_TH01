"""Chương trình menu dòng lệnh thẻ thành viên WinMart. Chạy: python main.py"""
from the_thanh_vien import make_members, find_member, register, add_points, redeem, cancel, normalize_phone


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    members = make_members()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:  # hết dữ liệu nhập (ví dụ nhập từ tệp): thoát như chọn 6
            choice = "6"

        if choice == "6":
            print(f"Đang có {len(members)} thành viên. Tạm biệt!")
            break
        if choice not in ("1", "2", "3", "4", "5"):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
            continue

        try:
            phone_text = input("Số điện thoại: ")
            if choice == "1":
                points = find_member(members, phone_text)
                print(f"Thành viên {normalize_phone(phone_text)}: {points} điểm")
            elif choice == "2":
                phone = register(members, phone_text)
                print(f"Đã đăng ký {phone}, điểm: 0")
            elif choice == "3":
                find_member(members, phone_text)  # báo lỗi số điện thoại trước khi hỏi số tiền
                amount_text = input("Số tiền hóa đơn (đồng): ")
                earned_points, total_points = add_points(members, phone_text, amount_text)
                print(f"Cộng {earned_points} điểm. Tổng: {total_points} điểm")
            elif choice == "4":
                find_member(members, phone_text)  # báo lỗi số điện thoại trước khi hỏi số điểm
                points_text = input("Số điểm muốn đổi: ")
                remaining_points = redeem(members, phone_text, points_text)
                print(f"Đổi điểm thành công. Còn lại: {remaining_points} điểm")
            else:  # choice == "5"
                cancelled_points = cancel(members, phone_text)
                print(f"Đã hủy thẻ {normalize_phone(phone_text)} ({cancelled_points} điểm bị hủy)")
        except ValueError as error:  # mọi lỗi dữ liệu: in thông báo rồi quay lại menu
            print(f"Lỗi: {error}")
        except EOFError:
            print(f"Đang có {len(members)} thành viên. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
