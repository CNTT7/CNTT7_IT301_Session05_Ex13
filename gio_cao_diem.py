"""Tìm khung giờ cao điểm của một quận cho đội tài xế GrabBike."""


def busiest_window_v1(trips, k):
    """Bộ (giờ bắt đầu, tổng số chuyến) của k giờ liên tiếp có nhiều chuyến nhất; bằng nhau lấy khung sớm nhất; k <= 0 hoặc k > len(trips) trả None."""
    # Giải pháp vét cạn: cộng lại từng khung độc lập.
    # Thời gian O(n * k), bộ nhớ phụ O(1).
    if k <= 0 or k > len(trips):
        return None

    best_start = 0
    best_total = 0
    first_window = True

    for start in range(len(trips) - k + 1):
        window_total = 0
        for offset in range(k):
            window_total += trips[start + offset]

        if first_window or window_total > best_total:
            best_start = start
            best_total = window_total
            first_window = False

    return best_start, best_total


def busiest_window_v2(trips, k):
    """Cùng kết quả với busiest_window_v1, cài theo giải pháp thứ hai."""
    # Cửa sổ trượt: cộng khung đầu rồi bỏ phần rời/nhận phần mới.
    # Thời gian O(n), bộ nhớ phụ O(1).
    if k <= 0 or k > len(trips):
        return None

    window_total = 0
    for offset in range(k):
        window_total += trips[offset]

    best_start = 0
    best_total = window_total

    for start in range(1, len(trips) - k + 1):
        window_total -= trips[start - 1]
        window_total += trips[start + k - 1]
        if window_total > best_total:
            best_start = start
            best_total = window_total

    return best_start, best_total


def window_message(trips, k):
    """Thông báo cho đội tài xế, dùng giải pháp đã chọn."""
    if k <= 0:
        return "Độ dài khung giờ phải lớn hơn 0."

    result = busiest_window_v2(trips, k)
    if result is None:
        return f"Chưa đủ dữ liệu: cần ít nhất {k} giờ."

    start, total = result
    return (
        f"Cao điểm {k} giờ: từ giờ thứ {start} đến giờ thứ {start + k - 1}, "
        f"{total} chuyến."
    )


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    day = [12, 8, 5, 4, 6, 20, 45, 60, 38, 25, 30, 41, 50, 33, 28, 31, 47, 66, 58, 40, 27, 22, 18, 15]
    print(window_message(day, 3))
    print(window_message(day, 1))
    print(window_message([5, 9, 9, 5], 2))
    print(window_message(day[:2], 3))
    print(window_message(day, 0))
    year = [(h * 37) % 101 for h in range(24 * 365 * 20)]
    print(window_message(year, 1000))
