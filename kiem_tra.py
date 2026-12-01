"""Bộ kiểm thử tự xây dựng theo 6 nhóm yêu cầu của đề bài Ex09.
Không phải tệp kiểm thử chính thức trên GitHub.
"""
import unittest
from khung_gio import parse_hour, count_by_hour, peak_hour_message


class TestKhungGio(unittest.TestCase):
    def test_01_parse_valid(self):
        for text, expected in [(" 09:05 ", 9), ("20:15", 20),
                               ("00:00", 0), ("23:59", 23), ("\t08:30\n", 8)]:
            with self.subTest(text=text):
                self.assertEqual(parse_hour(text), expected)

    def test_02_parse_invalid(self):
        for text in ["24:10", "07:60", "9:05", "ab:cd", "", " ",
                     "12-30", "12:3", "123:45", "+1:05", "12: 5",
                     "²1:00", "０９:０５", "-1:00"]:
            with self.subTest(text=text):
                self.assertIsNone(parse_hour(text))

    def test_03_count(self):
        times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10",
                 "21:02", "20:59", "07:60", "9:05"]
        expected = [0] * 24
        expected[9] = expected[13] = expected[21] = 1
        expected[20] = 3
        counts, invalid_count = count_by_hour(times)
        self.assertIsInstance(counts, list)
        self.assertTrue(all(type(x) is int for x in counts))
        self.assertEqual(counts, expected)
        self.assertEqual(invalid_count, 3)
        self.assertEqual(peak_hour_message(times),
                         "Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 3 dòng lỗi.")

    def test_04_tie_and_padding(self):
        self.assertEqual(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]),
                         "Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi.")
        self.assertEqual(peak_hour_message(["00:00", "00:59", "08:30"]),
                         "Giờ cao điểm: 00:00 - 00:59 (2 đơn). Bỏ qua 0 dòng lỗi.")
        self.assertEqual(peak_hour_message(["23:59", "00:00"]),
                         "Giờ cao điểm: 00:00 - 00:59 (1 đơn). Bỏ qua 0 dòng lỗi.")

    def test_05_empty_and_all_invalid(self):
        self.assertEqual(count_by_hour([]), ([0] * 24, 0))
        self.assertEqual(count_by_hour(["", "24:10"]), ([0] * 24, 2))
        self.assertEqual(peak_hour_message([]),
                         "Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi.")
        self.assertEqual(peak_hour_message(["", "24:10"]),
                         "Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi.")

    def test_06_single_pass_large_input(self):
        class OnePass:
            def __init__(self):
                self.used = False

            def __iter__(self):
                if self.used:
                    raise AssertionError("Không được duyệt đầu vào hai lần")
                self.used = True
                for _ in range(100_000):
                    yield "20:15"
                yield "24:10"

        expected = [0] * 24
        expected[20] = 100_000
        self.assertEqual(count_by_hour(OnePass()), (expected, 1))
        self.assertEqual(peak_hour_message(OnePass()),
                         "Giờ cao điểm: 20:00 - 20:59 (100000 đơn). Bỏ qua 1 dòng lỗi.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
