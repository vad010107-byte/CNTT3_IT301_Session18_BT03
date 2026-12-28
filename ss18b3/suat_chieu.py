"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [
        ["S01", "Lật Mặt 8", "19:30", 3, 42],
        ["S02", "Doraemon", "09:15", 1, 120],
        ["S03", "Lật Mặt 8", "09:15", 2, 42],
        ["S04", "Mai", "21:50", 1, 0],
        ["S05", "Doraemon", "14:00", 2, 80],
        ["S06", "Mai", "19:30", 1, 42],
    ]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    criterion = text.strip()
    if criterion not in ("1", "2", "3"):
        raise ValueError("Lựa chọn không hợp lệ, vui lòng nhập 1, 2 hoặc 3.")
    return criterion


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    criterion = check_criterion(criterion)

    def sort_key(show):
        code, film, time, room, seats = show
        if criterion == "1":
            return (time, room)
        if criterion == "2":
            return (-seats, time, room)  # dấu trừ: ghế nhiều đứng trước
        return (film, time)

    return sorted(shows, key=sort_key)


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    wanted = code.strip().upper()
    for show in shows:
        if show[0].upper() == wanted:
            return show
    raise ValueError("Không có suất " + wanted)


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    show = find_show(shows, code)
    text = seats_text.strip()
    if not text.isdecimal() or not 1 <= int(text) <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    quantity = int(text)
    if quantity > show[4]:
        raise ValueError("Suất %s chỉ còn %d ghế" % (show[0], show[4]))
    show[4] -= quantity  # chỉ trừ ghế khi mọi kiểm tra đã đạt
    return (show[0], show[4])


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    open_shows = [show for show in shows if show[4] > 0]
    return sort_shows(open_shows, "1")
