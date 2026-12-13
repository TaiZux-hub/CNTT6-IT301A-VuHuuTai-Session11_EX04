"""Giao diện dòng lệnh VnExpress Back Forward CLI."""

from doc_bao import Reader


MENU = """===== VNEXPRESS - ĐỌC BÁO =====
1. Xem bài đang đọc
2. Mở bài
3. Quay lại
4. Tiến tới
5. Xem lịch sử
6. Thoát"""

HISTORY_MENU = """----- XEM LỊCH SỬ -----
1. Bài có thể quay lại
2. Bài có thể tiến tới
3. Quay về menu chính"""


def show_history(reader):
    while True:
        print(HISTORY_MENU)
        choice = input("Chọn chức năng (1-3): ").strip()
        if choice == "1":
            print("Danh sách quay lại (bài gần nhất trước):")
            print(reader.get_history("back"))
        elif choice == "2":
            print("Danh sách tiến tới (bài gần nhất trước):")
            print(reader.get_history("forward"))
        elif choice == "3":
            return
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 3")
        print()


def main():
    reader = Reader()
    while True:
        print(MENU)
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(reader.view_current())
        elif choice == "2":
            code = input("Mã bài: ")
            result = reader.open_article(code)
            print(result)
        elif choice == "3":
            print(reader.go_back())
        elif choice == "4":
            print(reader.go_forward())
        elif choice == "5":
            show_history(reader)
        elif choice == "6":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 6")
        print()


if __name__ == "__main__":
    main()
