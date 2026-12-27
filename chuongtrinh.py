THUC_DON_MAC_DINH = ["Phở", "Bún chả", "Cơm rang"]


def kiem_tra_ten_mon_con(
    ten_mon: str, danh_sach_mon: list[str] | None = None
) -> bool:
    """Kiểm tra xem món ăn có nằm trong danh sách thực đơn hiện có hay không.

    Args:
        ten_mon: Tên món ăn người dùng nhập (ví dụ: "Phở", "Bún chả", "Cơm rang").
        danh_sach_mon: Danh sách món còn phục vụ. Nếu để None sẽ dùng thực đơn mặc định.

    Returns:
        bool: True nếu món có trong danh sách (không phân biệt hoa/thường và khoảng trắng thừa),
            ngược lại trả về False.
    """
    ds_mon = THUC_DON_MAC_DINH if danh_sach_mon is None else danh_sach_mon
    ten_chuan = ten_mon.strip().lower()
    ds_chuan = [mon.strip().lower() for mon in ds_mon]
    return ten_chuan in ds_chuan
