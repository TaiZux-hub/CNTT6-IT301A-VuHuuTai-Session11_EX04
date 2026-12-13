"""Nghiệp vụ điều hướng bài báo VnExpress."""

from collections import deque
import re


def check_code(code):
    """Kiểm tra mã bài dạng A và đúng 3 chữ số; không phân biệt hoa/thường."""
    return isinstance(code, str) and re.fullmatch(r"A\d{3}", code.strip(), re.IGNORECASE) is not None


class Reader:
    """Quản lý bài hiện tại, tối đa 5 bài quay lại và ngăn xếp tiến tới."""

    def __init__(self):
        self.current = "A100"
        self.back = deque(maxlen=5)
        self.forward = []

    def view_current(self):
        return f"Đang đọc: {self.current}"

    def open_article(self, code):
        """Mở bài mới sau khi kiểm tra mã."""
        if not check_code(code):
            return "Lỗi: Mã bài không hợp lệ"
        article_code = code.strip().upper()
        if article_code == self.current:
            return f"Lỗi: Bạn đang đọc bài {self.current}"

        # Bài hiện tại trở thành bài có thể quay lại.
        self.back.append(self.current)
        self.current = article_code
        # Mở bài mới làm mất toàn bộ lịch sử tiến tới.
        self.forward.clear()
        return f"Đang đọc: {self.current}"

    def go_back(self):
        """Quay về bài gần nhất; bài vừa rời đi được đưa lên forward."""
        if not self.back:
            return "Lỗi: Không có bài để quay lại"
        self.forward.append(self.current)
        self.current = self.back.pop()
        return f"Đang đọc: {self.current}"

    def go_forward(self):
        """Tiến tới bài vừa rời đi bằng thao tác quay lại gần nhất."""
        if not self.forward:
            return "Lỗi: Không có bài để tiến tới"
        self.back.append(self.current)
        self.current = self.forward.pop()
        return f"Đang đọc: {self.current}"

    def get_history(self, direction="back"):
        """Trả về lịch sử theo thứ tự bài sẽ được mở tiếp theo trước."""
        if direction == "back":
            items = list(reversed(self.back))
        elif direction == "forward":
            items = list(reversed(self.forward))
        else:
            return "Lỗi: Lựa chọn lịch sử không hợp lệ"
        return "\n".join(items) if items else "(trống)"

    # Tên gọi tương đương để tiện tích hợp/kiểm thử.
    view = view_current
    open = open_article
    back_article = go_back
    forward_article = go_forward
