def parse_hour(text):
    """Trả về giờ của chuỗi HH:MM hợp lệ, hoặc None."""
    text = text.strip()

    if len(text) != 5 or text[2] != ":":
        return None

    hour_text = text[:2]
    minute_text = text[3:]
    if not (hour_text.isascii() and hour_text.isdigit()
            and minute_text.isascii() and minute_text.isdigit()):
        return None

    hour = int(hour_text)
    minute = int(minute_text)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None
    return hour


def count_by_hour(times):
    """Trả về (24 ô đếm theo giờ, số dòng lỗi)."""
    # 24 ô đếm cố định: O(1) bộ nhớ theo số dòng.
    counts = [0] * 24
    invalid_count = 0

    # Duyệt times đúng một lần: O(n) với độ dài mỗi dòng giới hạn.
    for text in times:
        hour = parse_hour(text)
        if hour is None:  # Giờ 0 vẫn là giờ hợp lệ.
            invalid_count += 1
        else:
            counts[hour] += 1
    return counts, invalid_count


def peak_hour_message(times):
    """Trả về thông báo giờ cao điểm, ưu tiên giờ sớm nếu hòa."""
    counts, invalid_count = count_by_hour(times)
    peak_hour = 0

    # Duyệt 24 ô đếm, không duyệt lại times: O(1).
    for hour in range(1, 24):
        # Chỉ cập nhật khi lớn hơn để giữ giờ sớm hơn nếu hòa.
        if counts[hour] > counts[peak_hour]:
            peak_hour = hour

    peak_count = counts[peak_hour]
    if peak_count == 0:
        return (
            f"Chưa có đơn hàng hợp lệ. "
            f"Bỏ qua {invalid_count} dòng lỗi."
        )
    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - "
        f"{peak_hour:02d}:59 ({peak_count} đơn). "
        f"Bỏ qua {invalid_count} dòng lỗi."
    )


if __name__ == "__main__":
    # Kịch bản dựng lại theo đề bài vì không tải được tệp khởi đầu.
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10",
             "21:02", "20:59", "07:60", "9:05"]
    print('parse_hour(" 09:05 "):', parse_hour(" 09:05 "),
          '| parse_hour("24:10"):', parse_hour("24:10"))
    counts, invalid_count = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid_count)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:00", "00:59", "08:30"]))
    print(peak_hour_message(["ab:cd", ""]))
    print(peak_hour_message([]))
