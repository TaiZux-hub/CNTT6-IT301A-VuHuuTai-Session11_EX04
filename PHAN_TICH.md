# PHÂN TÍCH – VnExpress Back Forward CLI

## 1. Thiết kế dữ liệu

- `current`: mã bài đang đọc, ban đầu là `A100`.
- `back`: `deque(maxlen=5)`, lưu các bài có thể quay lại. Phần tử cuối là bài quay lại tiếp theo.
- `forward`: list dùng như ngăn xếp; phần tử cuối là bài tiến tới tiếp theo.
- `check_code(code)`: chấp nhận mã gồm chữ A và đúng 3 chữ số, không phân biệt chữ hoa/thường. Mã hợp lệ được chuẩn hóa thành chữ hoa.

## 2. Input/Output từng chức năng

| Chức năng | Input | Output và xử lý |
|---|---|---|
| Xem bài đang đọc | Chọn `1` | In `Đang đọc: <mã>`. Không thay đổi dữ liệu. |
| Mở bài | Chọn `2`, nhập mã | Mã sai: `Lỗi: Mã bài không hợp lệ`. Mã trùng current: `Lỗi: Bạn đang đọc bài <mã>`. Mã hợp lệ khác current: append current vào back, cập nhật current, xóa forward; in `Đang đọc: <mã mới>`. |
| Quay lại | Chọn `3` | Nếu back rỗng: `Lỗi: Không có bài để quay lại`. Nếu có: đẩy current vào forward, lấy bài cuối back làm current. |
| Tiến tới | Chọn `4` | Nếu forward rỗng: `Lỗi: Không có bài để tiến tới`. Nếu có: append current vào back, pop forward thành current. |
| Xem lịch sử | Chọn `5`, chọn loại lịch sử | Hiển thị danh sách back hoặc forward theo thứ tự bài sẽ được mở tiếp theo trước. Rỗng hiển thị `(trống)`. Chỉ đọc, không thay đổi cấu trúc. |
| Thoát | Chọn `6` | In thông báo thoát và kết thúc. |

### Nhập sai

- Mã `a201` hợp lệ và được chuẩn hóa thành `A201`.
- Mã thiếu/sai tiền tố, sai số chữ số, có ký tự thừa hoặc rỗng: báo `Lỗi: Mã bài không hợp lệ`.
- Mở lại đúng bài đang đọc: báo lỗi riêng; không thay đổi back/forward.
- Quay lại hoặc tiến tới khi danh sách tương ứng rỗng: báo lỗi, không dừng chương trình.
- Lựa chọn menu chính ngoài 1–6: `Lỗi: Vui lòng chọn chức năng từ 1 đến 6`.
- Lựa chọn menu lịch sử ngoài 1–3: `Lỗi: Vui lòng chọn chức năng từ 1 đến 3`.

## 3. Luồng chương trình

```text
Tạo Reader (current=A100, back rỗng, forward rỗng)
Lặp:
    In menu chính, đọc lựa chọn
    1: hiển thị current
    2: đọc mã, kiểm tra; nếu hợp lệ và khác current:
       thêm current vào back, cập nhật current, xóa forward
    3: nếu back có bài: chuyển current sang forward, lấy đỉnh back
    4: nếu forward có bài: chuyển current sang back, lấy đỉnh forward
    5: mở menu phụ:
       1 hiển thị back theo thứ tự đảo
       2 hiển thị forward theo thứ tự đảo
       3 trở về menu chính
    6: thoát
    lựa chọn khác: in lỗi và tiếp tục
```

## 4. Mô phỏng màn hình mẫu

Quy ước: trong `back` và `forward`, phần tử bên phải là đỉnh/được lấy trước. Với `deque`, phần tử đầu bên trái là cũ nhất và sẽ tự rơi khỏi deque khi vượt giới hạn.

| Bước | Thao tác | current | back (cũ → mới) | forward (đáy → đỉnh) |
|---|---|---|---|---|
| 0 | Bắt đầu | `A100` | `[]` | `[]` |
| 1 | Quay lại | `A100` | `[]` | `[]` |
| 2 | Mở `a201` | `A201` | `[A100]` | `[]` |
| 3 | Mở `A202` | `A202` | `[A100, A201]` | `[]` |
| 4 | Mở lại `A202` | `A202` | `[A100, A201]` | `[]` |

Bước 1 báo `Lỗi: Không có bài để quay lại`. Bước 4 báo `Lỗi: Bạn đang đọc bài A202`. Hai thao tác lỗi không làm đổi trạng thái.

## 5. Xử lý các bẫy

1. **Mở bài mới sau khi quay lại:** `forward.clear()` được gọi khi mở một mã hợp lệ khác current. Lịch sử tiến tới cũ không còn sử dụng được.
2. **Đủ 5 bài:** `deque(maxlen=5)` tự loại phần tử ở đầu deque khi `append` thêm phần tử thứ sáu. Phần tử mới nhất được giữ ở cuối, không cần tự xóa bằng chỉ số.
3. **Thứ tự:** quay lại dùng `back.pop()` để lấy bài mới nhất. Tiến tới dùng `forward.pop()` để lấy bài vừa rời đi gần nhất.
4. **Xem không làm đổi:** lịch sử được tạo từ bản sao (`list(...)`) và đảo thứ tự; không pop hoặc sửa deque/list gốc.
5. **Nhập sai:** mã sai và mã trùng current không làm đổi lịch sử. Lỗi back/forward rỗng và menu sai chỉ in thông báo rồi tiếp tục.

## 6. Vì sao không xóa đầu list thủ công?

Nếu dùng list và gọi `pop(0)` hoặc `del list[0]`, Python phải dịch chuyển các phần tử còn lại để lấp vị trí đầu, nên mỗi lần xóa là O(n). Khi lịch sử dài, thao tác này tốn thời gian và dễ viết sai chỉ số, có thể xóa nhầm bài mới.

`deque(maxlen=5)` giới hạn độ dài tối đa là 5. Khi deque đã đủ 5 phần tử mà gọi `append(x)`, deque tự loại phần tử cũ nhất ở đầu và thêm `x` vào cuối. Bài vừa đọc (mới nhất) luôn được giữ.

## 7. Độ phức tạp

| Thao tác | Độ phức tạp |
|---|---:|
| `deque.append`, `deque.pop`, `deque` tự loại đầu khi maxlen đầy | O(1) |
| `list.append`, `list.pop()` ở cuối | O(1) trung bình |
| `forward.clear()` | O(n) theo số phần tử cần xóa |
| Xem current | O(1) |
| Xem lịch sử | O(n), do tạo bản sao/đảo thứ tự để hiển thị |
| Kiểm tra mã | O(1) với độ dài mã giới hạn nhỏ |

Đặt đỉnh ngăn xếp `forward` ở cuối list giúp `append` và `pop()` hiệu quả O(1) trung bình; không dùng `insert(0)`/`pop(0)` vì các thao tác đầu list cần dịch chuyển phần tử.
