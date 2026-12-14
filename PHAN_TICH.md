# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| 1. Xem lộ trình | Không có (`route` hiện tại) | `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` | Lộ trình rỗng: `Chưa có điểm dừng nào.` |
| 2. Chèn điểm dừng | `pos` (`int`), `name` (`str`) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>Vị trí ngoài `1..n+1`: `Lỗi: Vị trí phải từ 1 đến <n+1>`<br>Tên rỗng / >40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| 3. Xóa điểm dừng | `pos` (`int`) | `Đã xóa <tên> (dịch <k> điểm).` | Lộ trình rỗng hoặc vị trí ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>`<br>Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên` |
| 4.1. Đảo ngược lộ trình | Lựa chọn `1` (`str`) | `Đã đảo ngược (<số> lần đổi chỗ).` | Lộ trình rỗng hoặc 1 điểm: `0` lần đổi chỗ, giữ nguyên |
| 4.2. Bắt đầu từ điểm thứ k | Lựa chọn `2` (`str`), `k` (`int`) | `Đã xoay (<số> lần đổi chỗ).` | `k = 1`: giữ nguyên (`0` lần đổi chỗ); `k = n`: điểm cuối lên đầu; `k` sai: `Lỗi: Vị trí phải từ 1 đến <n>` |
| Menu chính / phụ sai | Ký tự sai (`str`) | — | Menu phụ sai: `Lựa chọn không hợp lệ.`<br>Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 5. Thoát | Lựa chọn `5` (`str`) | `Chúc tài xế giao hàng thuận lợi!` | — |

## 2. Luồng chương trình

1. Khởi tạo `route = make_route()` (5 điểm dừng mẫu) và lặp `while True`.
2. In menu chính bằng `show_menu()` và đọc lựa chọn.
3. Chọn `1`: in lộ trình đánh số từ `1` nối bằng ` -> `.
4. Chọn `2`: đọc vị trí qua `read_pos` và tên điểm dừng, gọi `insert_stop` trong `try...except ValueError`, thành công thì in số điểm đã dịch sang phải.
5. Chọn `3`: đọc vị trí qua `read_pos`, gọi `remove_stop` trong `try...except ValueError`, thành công thì in tên điểm đã xóa và số điểm đã dịch sang trái.
6. Chọn `4`: gọi `arrange_menu(route)` với lựa chọn `1` (đảo toàn bộ) hoặc `2` (xoay bắt đầu từ điểm thứ `k` bằng 3 lần đảo đoạn tại chỗ), bắt `ValueError` nếu có.
7. Chọn `5`: in thông báo kết thúc và `break`.
8. Nhập sai lựa chọn menu chính: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và tiếp tục vòng lặp.

## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
| :--- | :---: | :---: | :---: | :---: |
| Chèn | `n` điểm (với `n` điểm hiện có; tổng độ dài sau chèn là `n + 1`) | khoảng `n / 2` điểm | `0` điểm | $O(n)$ |
| Xóa | `n - 1` điểm | khoảng `n / 2` điểm | `0` điểm | $O(n)$ |

* **Chiều dịch đúng chiều:** Khi chèn, ta thêm một ô ở cuối rồi duyệt ngược từ cuối về vị trí chèn (`route[idx] = route[idx - 1]`) để không ghi đè dữ liệu chưa kịp dịch. Khi xóa, ta duyệt xuôi từ vị trí xóa tới `n - 2` (`route[idx] = route[idx + 1]`) rồi `pop()` ô cuối.

## 4. Xoay bằng ba lần đảo

Ví dụ chạy tay trên 5 điểm mẫu với `k = 3` (điểm bắt đầu mới là `Nhà thờ Đức Bà` ở chỉ số `2`; đoạn đầu cần đưa xuống cuối là `["Kho Quận 1", "Chợ Bến Thành"]` ở chỉ số `0..1`, đoạn sau là `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` ở chỉ số `2..4`):

| Bước | Lộ trình sau bước |
| :--- | :--- |
| Đảo đoạn đầu (`0..1`) | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` (1 lần đổi chỗ) |
| Đảo đoạn sau (`2..4`) | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` (1 lần đổi chỗ) |
| Đảo cả list (`0..4`) | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` (2 lần đổi chỗ) |

* **Vì sao ba lần đảo cho đúng kết quả:** Đảo riêng đoạn trước (`A -> A^R`) và đoạn sau (`B -> B^R`) tạo ra `A^R B^R`; khi đảo toàn bộ `(A^R B^R)^R` ta thu được `B A`, tức đoạn từ điểm `k` lên đầu và đoạn trước `k` chuyển xuống cuối theo đúng thứ tự ban đầu.
* **Số lần đổi chỗ theo `n`:** Mỗi lần đảo đoạn độ dài `m` tốn `m // 2` lần đổi chỗ. Tổng cộng 3 lần đảo tốn tối đa khoảng `n` lần đổi chỗ (với ví dụ trên là `1 + 1 + 2 = 4` lần đổi chỗ), độ phức tạp thời gian $O(n)$ nên xoay lộ trình `200.000` điểm chạy dưới 2 giây.
* **Bộ nhớ phụ so với cách cắt lát:** Chỉ dùng vài biến chỉ số (`left`, `right`, `swaps`) nên bộ nhớ phụ là $O(1)$ (tại chỗ), khác với cách cắt lát `route[k-1:] + route[:k-1]` vốn tạo thêm list mới tốn $O(n)$ bộ nhớ phụ[cite: 5, 6].