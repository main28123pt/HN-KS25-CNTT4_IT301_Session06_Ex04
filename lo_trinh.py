"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def _check_int_pos(pos, min_val, max_val):
    """Kiểm tra pos là số nguyên hợp lệ (không nhận bool) trong [min_val, max_val]."""
    if type(pos) is bool or type(pos) is not int:
        raise ValueError(f"Vị trí phải từ {min_val} đến {max_val}")
    if pos < min_val or pos > max_val:
        raise ValueError(f"Vị trí phải từ {min_val} đến {max_val}")


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    max_pos = len(route) + 1
    _check_int_pos(pos, 1, max_pos)
    clean_name = check_name(name)

    target_idx = pos - 1
    # Thêm một ô tạm ở cuối để tạo chỗ trống dịch sang phải
    route.append(None)
    shifts = 0

    # Dịch các phần tử từ cuối về target_idx sang phải 1 ô
    idx = len(route) - 1
    while idx > target_idx:
        route[idx] = route[idx - 1]
        shifts += 1
        idx -= 1

    route[target_idx] = clean_name
    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    n = len(route)
    if n == 0 or type(pos) is bool or type(pos) is not int or pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    target_idx = pos - 1
    removed_name = route[target_idx]
    shifts = 0

    # Dịch các phần tử phía sau lên trước sang trái 1 ô
    idx = target_idx
    while idx < n - 1:
        route[idx] = route[idx + 1]
        shifts += 1
        idx += 1

    route.pop()
    return (removed_name, shifts)


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    n = len(route)
    if n == 0 or i < 0 or j >= n or i >= j:
        return 0

    swaps = 0
    left = i
    right = j
    while left < right:
        route[left], route[right] = route[right], route[left]
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    n = len(route)
    _check_int_pos(k, 1, n)

    if n <= 1 or k == 1:
        return 0

    # Đưa đoạn [0 .. k-2] xuống cuối bằng 3 lần đảo đoạn tại chỗ
    cut = k - 1
    swaps = 0
    swaps += reverse_range(route, 0, cut - 1)
    swaps += reverse_range(route, cut, n - 1)
    swaps += reverse_range(route, 0, n - 1)
    return swaps