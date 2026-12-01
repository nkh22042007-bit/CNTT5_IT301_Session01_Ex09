# PHÂN TÍCH VÀ THIẾT KẾ – IT301 Session 01 Ex09

## 1. Phân tích Input/Output

| Hàm | Input | Output |
|---|---|---|
| `parse_hour(text)` | `text`: chuỗi (`str`) dạng HH:MM, có thể thừa khoảng trắng hoặc sai định dạng | `int` từ 0 đến 23 nếu hợp lệ; `None` nếu lỗi |
| `count_by_hour(times)` | `times`: danh sách chuỗi (`list[str]`); cũng có thể nhận iterable chuỗi | Tuple `(counts, invalid_count)` gồm list đúng 24 số nguyên không âm và một số nguyên đếm dòng lỗi |
| `peak_hour_message(times)` | Danh sách chuỗi (`list[str]`), có thể rỗng hoặc chứa dòng lỗi | Chuỗi (`str`) thông báo giờ cao điểm, số đơn và số dòng lỗi; nếu không có đơn hợp lệ thì trả thông báo riêng |

Các trường hợp thường và năm bẫy:

| Trường hợp | `parse_hour` | `count_by_hour` | `peak_hour_message` |
|---|---|---|---|
| Thường: `["20:15", "20:47"]` | Mỗi dòng trả `20` | `counts[20] = 2`, lỗi 0 | `Giờ cao điểm: 20:00 - 20:59 (2 đơn). Bỏ qua 0 dòng lỗi.` |
| Bẫy 1: `[" 09:05 "]` | `9` | `counts[9] = 1`, lỗi 0 | `Giờ cao điểm: 09:00 - 09:59 (1 đơn). Bỏ qua 0 dòng lỗi.` |
| Bẫy 2: `["20:15", "24:10", "07:60", "9:05", "ab:cd", ""]` | `20` cho dòng đầu, `None` cho 5 dòng lỗi | `counts[20] = 1`, lỗi 5 | `Giờ cao điểm: 20:00 - 20:59 (1 đơn). Bỏ qua 5 dòng lỗi.` |
| Bẫy 3: `["13:10", "08:00", "13:55", "08:30"]` | Lần lượt `13, 8, 13, 8` | `counts[13] = counts[8] = 2`, lỗi 0 | `Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi.` |
| Bẫy 4: `["00:00", "00:59", "08:30"]` | Lần lượt `0, 0, 8` | `counts[0] = 2`, `counts[8] = 1`, lỗi 0 | `Giờ cao điểm: 00:00 - 00:59 (2 đơn). Bỏ qua 0 dòng lỗi.` |
| Bẫy 5a: `["ab:cd", ""]` | `None` cho cả hai dòng | 24 ô bằng 0, lỗi 2 | `Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi.` |
| Bẫy 5b: `[]` | Không gọi hàm | 24 ô bằng 0, lỗi 0 | `Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi.` |

Các ô không được nêu trong bảng đều bằng 0. Giờ 0 là giá trị hợp lệ nên phải dùng `hour is None` để nhận biết lỗi, không dùng `if not hour`.

## 2. Thiết kế 24 ô đếm

Một ngày có đúng 24 giờ (0–23). Chỉ cần biết mỗi giờ có bao nhiêu đơn, không cần biết mã đơn hay phút đặt cụ thể. Khởi tạo `counts = [0] * 24` và `invalid_count = 0`. Với mỗi chuỗi, gọi `parse_hour`: nếu kết quả là `None`, tăng biến lỗi; nếu hợp lệ, tăng `counts[hour]` một đơn vị.

Sau khi xử lý xong mỗi dòng, ô `counts[h]` lưu số dòng hợp lệ thuộc giờ h trong phần dữ liệu đã duyệt. Khi hết dữ liệu, các ô chứa toàn bộ tần suất cần để tìm giờ cao điểm. Tổng 24 ô cộng số lỗi bằng số dòng đầu vào. Số ô luôn cố định nên không cần lưu từng đơn.

Kịch bản dựng lại theo ví dụ và output của đề (không truy cập được tệp khởi đầu):

```python
["20:15", " 09:05 ", "20:47", "13:30", "24:10",
 "21:02", "20:59", "07:60", "9:05"]
```

Sơ đồ 24 ô sau khi đếm:

```text
Giờ : 00 01 02 03 04 05 06 07 08 09 10 11
Đếm :  0  0  0  0  0  0  0  0  0  1  0  0
Giờ : 12 13 14 15 16 17 18 19 20 21 22 23
Đếm :  0  1  0  0  0  0  0  0  3  1  0  0
```

Các ô khác 0: giờ 09 = 1; giờ 13 = 1; giờ 20 = 3; giờ 21 = 1. Có 6 dòng hợp lệ và 3 dòng lỗi, tổng 9 dòng. Giờ 20 là giờ cao điểm.

## 3. Thứ tự kiểm tra trong parse_hour

1. Dùng `strip()` xóa khoảng trắng hai đầu.
2. Kiểm tra độ dài đúng 5 ký tự; nếu sai trả `None`.
3. Kiểm tra ký tự tại chỉ số 2 là dấu `:`; nếu sai trả `None`.
4. Lấy hai ký tự giờ và hai ký tự phút; kiểm tra đều là chữ số ASCII (0–9). Kết hợp `isascii()` và `isdigit()` để loại cả ký tự như `²`.
5. Gọi `int()` chuyển giờ, phút thành số nguyên sau khi đã kiểm tra định dạng.
6. Kiểm tra giờ nằm trong [0, 23], phút trong [0, 59]. Nếu sai trả `None`; nếu đúng trả giờ.

Kiểm tra độ dài trước để tránh truy cập chỉ số không tồn tại (`IndexError`) và loại `9:05`. Kiểm tra dấu `:` để bảo đảm đúng cấu trúc HH:MM; ví dụ `12-30` có thể chuyển từng phần số nhưng vẫn sai định dạng. Kiểm tra chữ số trước `int()` để tránh `ValueError` với `ab:cd`, đồng thời không chấp nhận dấu cộng hay khoảng trắng bên trong mà `int()` có thể bỏ qua. Kiểm tra miền giá trị sau khi chuyển số để loại `24:10`, `07:60`.

## 4. Mã giả peak_hour_message

```text
FUNCTION peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)
    peak_hour = 0
    FOR hour FROM 1 TO 23:
        IF counts[hour] > counts[peak_hour]:
            peak_hour = hour
    peak_count = counts[peak_hour]
    IF peak_count == 0:
        RETURN thông báo chưa có đơn hợp lệ và số dòng lỗi
    RETURN thông báo giờ cao điểm (định dạng hai chữ số),
           peak_count và invalid_count
```

Duyệt từ giờ 0 đến giờ 23 và chỉ cập nhật khi gặp số đơn **lớn hơn** (`>`), không cập nhật khi bằng nhau. Do đó giờ đầu tiên đạt tần suất lớn nhất luôn được giữ, bảo đảm chọn giờ sớm hơn. Dùng `>=` sẽ chọn giờ muộn hơn khi hòa. Định dạng `:02d` giúp giờ 0 thành `00`, giờ 8 thành `08`.

## 5. Mở rộng: tìm khung giờ vắng nhất có ít nhất một đơn

Tái sử dụng `counts`, thêm biến `quiet_hour = None`. Duyệt 24 giờ theo thứ tự tăng dần; bỏ qua ô bằng 0, chỉ cập nhật khi tìm thấy số đơn dương nhỏ hơn mức thấp nhất hiện tại. Có thể ghép vào vòng lặp tìm giờ cao điểm hoặc dùng vòng lặp 24 ô riêng.

```text
quiet_hour = None
FOR hour FROM 0 TO 23:
    IF counts[hour] > 0:
        IF quiet_hour IS None OR counts[hour] < counts[quiet_hour]:
            quiet_hour = hour
```

Nếu `quiet_hour` vẫn là `None` thì không có giờ hợp lệ. Khi nhiều giờ có cùng số đơn thấp nhất, chọn giờ sớm hơn theo quy tắc tương tự (đây là lựa chọn thiết kế đề xuất). Không cần duyệt lại danh sách đơn, không thêm list hay dict. Thời gian vẫn O(n), bộ nhớ phụ vẫn O(1) theo n; chỉ thêm O(24) = O(1) thời gian và một biến.

## 6. Phân tích độ phức tạp Big-O

Gọi n là số dòng thời điểm đặt hàng. Theo mô hình bài tập, độ dài từng dòng được giới hạn; phép toán trên số nguyên được tính là O(1).

| Hàm | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| `parse_hour` | O(1) | O(1) | Kiểm tra chuỗi ngắn, chuyển hai số |
| `count_by_hour` | O(n) | O(1) | Duyệt n dòng một lần, dùng đúng 24 ô đếm và các biến đơn |
| `peak_hour_message` | O(n) | O(1) | Gọi hàm đếm O(n), duyệt thêm 24 ô O(1), định dạng thông báo |

Nếu cho phép chuỗi lỗi dài tùy ý, gọi L là độ dài một dòng, S là tổng độ dài các dòng và M là độ dài dòng lớn nhất. `strip()` có thể tốn O(L) thời gian và O(L) bộ nhớ tạm cho một dòng; hai hàm xử lý danh sách có thời gian O(n + S) và bộ nhớ tạm O(1 + M) trong trường hợp xấu nhất, không giữ các chuỗi đã xử lý. Các kết luận O(n) và O(1) theo số dòng ở bảng giả định độ dài dòng bị giới hạn. Theo mô hình bit, các số đếm và chuỗi hiển thị số đơn có thể cần O(log(n + 1)) ký tự/bit; đây không phải list lưu từng đơn.

So sánh hai cách (trong trường hợp xấu nhất, n dòng đều hợp lệ):

| Phương pháp | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Lưu từng giờ vào list, sắp xếp rồi đếm các nhóm liên tiếp | O(n log n) | O(n) |
| 24 ô đếm tần suất | O(n) | O(1) |

Cách sắp xếp phải lưu tới n giờ, sắp xếp so sánh O(n log n) trong trường hợp xấu nhất, rồi duyệt các nhóm O(n). Cách đếm tần suất không cần sắp xếp và chỉ duyệt dữ liệu một lần. Với hàng trăm nghìn đơn, số ô đếm vẫn chỉ là 24, không phụ thuộc n.
