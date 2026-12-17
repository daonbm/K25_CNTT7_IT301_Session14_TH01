"""Thẻ thành viên WinMart: tra, đăng ký, tích điểm, đổi điểm, hủy thẻ theo số điện thoại."""


def normalize_phone(text):
    """Có sẵn. Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn. Dữ liệu mẫu: số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


PHONE_ERROR = "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
AMOUNT_ERROR = "Số tiền phải là số nguyên từ 1000 trở lên"
POINTS_ERROR = "Số điểm đổi phải là số nguyên dương"
POINTS_PER_UNIT = 1000  # mỗi 1.000 đồng hóa đơn được 1 điểm


def check_phone(phone):
    """Số đã chuẩn hóa: 10 chữ số, bắt đầu bằng 0; sai thì ValueError."""
    # isascii() loại các "chữ số" Unicode như '²' mà isdigit() vẫn chấp nhận
    is_valid = len(phone) == 10 and phone.isascii() and phone.isdigit() and phone.startswith("0")
    if not is_valid:
        raise ValueError(PHONE_ERROR)
    return phone


def get_member_phone(members, text):
    """Chuẩn hóa, kiểm tra số và đảm bảo số đang là thành viên; trả số đã chuẩn hóa."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:  # tra khóa trong dict: O(1) trung bình, không duyệt danh sách
        raise ValueError(f"Không có thành viên {phone}")
    return phone


def parse_int(text, error_message):
    """Đổi chuỗi sang số nguyên; chữ, số thập phân, chuỗi rỗng thì ValueError(error_message)."""
    try:
        return int(text.strip())
    except ValueError:
        raise ValueError(error_message) from None


def find_member(members, text):
    """Điểm của thành viên; không có thì ValueError("Không có thành viên <số>")."""
    phone = get_member_phone(members, text)
    return members[phone]


def register(members, text):
    """Đăng ký thành viên mới với 0 điểm; trả số đã chuẩn hóa."""
    phone = check_phone(normalize_phone(text))
    if phone in members:  # chuẩn hóa trước nên '0912 345 678' và '0912345678' là một khóa
        raise ValueError("Số điện thoại đã là thành viên")
    members[phone] = 0
    return phone

def add_points(members, text, amount_text):
    """Tích điểm: mỗi 1.000 đồng hóa đơn được 1 điểm; trả (điểm cộng, tổng điểm)."""
    phone = get_member_phone(members, text)
    amount = parse_int(amount_text, AMOUNT_ERROR)
    if amount < POINTS_PER_UNIT:  # dưới 1.000 hoặc âm
        raise ValueError(AMOUNT_ERROR)
    earned_points = amount // POINTS_PER_UNIT
    # chỉ cập nhật dict sau khi mọi kiểm tra đã qua, nên lỗi không làm đổi điểm
    members[phone] += earned_points
    return earned_points, members[phone]


def redeem(members, text, points_text):
    """Đổi điểm; trả số điểm còn lại."""
    phone = get_member_phone(members, text)
    points = parse_int(points_text, POINTS_ERROR)
    if points <= 0:
        raise ValueError(POINTS_ERROR)
    current_points = members[phone]
    if points > current_points:
        raise ValueError(f"Không đủ điểm (hiện có {current_points})")
    members[phone] = current_points - points
    return members[phone]


def cancel(members, text):
    """Hủy thẻ; trả số điểm bị hủy theo thẻ."""
    phone = get_member_phone(members, text)
    return members.pop(phone)  # xóa khóa khỏi dict, trả điểm của thẻ
