"""Kiểm tra nhanh Reader và luồng CLI bằng subprocess."""

import subprocess
import sys
import unittest
from pathlib import Path

from doc_bao import Reader, check_code


class ReaderTests(unittest.TestCase):
    def test_check_code(self):
        self.assertTrue(check_code("a201"))
        self.assertTrue(check_code("A999"))
        self.assertFalse(check_code("A20"))
        self.assertFalse(check_code("B201"))
        self.assertFalse(check_code("A201x"))

    def test_back_forward_and_new_article(self):
        reader = Reader()
        self.assertEqual(reader.go_back(), "Lỗi: Không có bài để quay lại")
        reader.open_article("a201")
        reader.open_article("A202")
        self.assertEqual(reader.go_back(), "Đang đọc: A201")
        self.assertEqual(reader.go_forward(), "Đang đọc: A202")
        reader.go_back()
        reader.open_article("A303")
        self.assertEqual(reader.go_forward(), "Lỗi: Không có bài để tiến tới")

    def test_maxlen_keeps_five_newest(self):
        reader = Reader()
        for number in range(201, 208):
            reader.open_article(f"A{number}")
        self.assertEqual(list(reader.back), ["A202", "A203", "A204", "A205", "A206"])
        self.assertEqual(reader.current, "A207")

    def test_view_history_does_not_mutate(self):
        reader = Reader()
        reader.open_article("A201")
        reader.open_article("A202")
        before_back = list(reader.back)
        before_forward = list(reader.forward)
        self.assertEqual(reader.get_history("back"), "A201\nA100")
        self.assertEqual(list(reader.back), before_back)
        self.assertEqual(list(reader.forward), before_forward)

    def test_cli_messages(self):
        root = Path(__file__).resolve().parent
        inputs = "3\n2\na201\n2\nA202\n2\nA202\n2\nbad\n4\n5\n1\n2\n3\n9\n6\n"
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=root,
            input=inputs,
            text=True,
            capture_output=True,
            timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        for message in (
            "Lỗi: Không có bài để quay lại",
            "Đang đọc: A201",
            "Đang đọc: A202",
            "Lỗi: Bạn đang đọc bài A202",
            "Lỗi: Mã bài không hợp lệ",
            "Lỗi: Không có bài để tiến tới",
            "Danh sách quay lại (bài gần nhất trước):",
            "Lỗi: Vui lòng chọn chức năng từ 1 đến 6",
        ):
            self.assertIn(message, result.stdout)


if __name__ == "__main__":
    unittest.main()
