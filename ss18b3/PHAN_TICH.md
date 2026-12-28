# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng         | Dữ liệu nhập (kiểu)         | Kết quả in ra khi hợp lệ        | Thông báo trong các bẫy                                             |
| ----------------- | --------------------------- | ------------------------------- | :------------------------------------------------------------------ |
| 1.xem suất chiếu  | tiêu chí "1","2","3" string | danh sách suất đã xếp           | Lỗi: Lựa chọn không hợp lệ,vui lòng nhập 1,2,3                      |
| 2. đặt vé         | mã(str),số vé(int)          | đã đặt được vé suất<mã>         | lỗi: không có suất, số vé phải từ 1 đến 10, suất<mã> chỉ còn>k< ghế |
| 3.xem suất còn vé | kh có                       | đã đặt vé suất >mã<,còn >k< ghế | số ghế k được in                                                    |
| 4. thoát          | kh có                       | tạm biẹt                        | suất 0 ghế kh được in                                               |

## 2. Luồng chương trình

1.tạo dữ liệu bằng make_shows()

2.lặp in menu, đọc lựa chọn

3.chọn 1:đọc tiêu chí,kiểm tra,xếp,in

4.chọn 2: đọc mã và số vé. tìm suất , kiểm tra số vé kiểm tra ghế còn, rồi mới trừ ghế.

5.chọn 3: lọc suất còn ghế, xếp theo tiêu chí 1,rồi in

6.chọn 4:thoát

7.gặp valueError thì in lỗi

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

| Tiêu chí | Khóa                 |
| -------- | -------------------- |
| 1        | `(giờ, phòng)`       |
| 2        | `(-ghế, giờ, phòng)` |
| 3        | `(tên phim, giờ)`    |

Chạy tay tiêu chí 2:

| Mã  | Khóa               |
| --- | ------------------ |
| S01 | (-42, "19:30", 3)  |
| S02 | (-120, "09:15", 1) |
| S03 | (-42, "09:15", 2)  |
| S04 | (0, "21:50", 1)    |
| S05 | (-80, "14:00", 2)  |
| S06 | (-42, "19:30", 1)  |

Python so phần tử đầu trước, bằng nhau mới so phần tử tiếp theo. Kết quả: **S02, S05, S03, S06, S01, S04**.

## 4. Vì sao reverse=True sai

`reverse=True` đảo ngược **cả khóa**, không chỉ số ghế. Với khóa `(ghế, giờ, phòng)`, ghế giảm đúng nhưng giờ và phòng cũng bị giảm. Kết quả sai là S02, S05, **S01, S06, S03**, S04, trong khi đúng phải là S03, S06, S01. Vì vậy chỉ đặt dấu trừ trước số ghế.

## 5. Big-O, sorted và list.sort()

- `sorted` tốn O(n log n) trong trường hợp xấu nhất, O(n) khi dữ liệu đã xếp sẵn. Bộ nhớ thêm O(n).
- `find_show` tốn O(n). `still_open` tốn O(n log n).
- `sorted(shows)` trả về list mới, giữ nguyên lịch gốc.
- `shows.sort()` sửa thẳng list gốc và trả về `None`, nên không dùng ở đây.
