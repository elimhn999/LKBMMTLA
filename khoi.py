THUC_DON = ["Phở", "Bún chả", "Cơm rang"]


def kiem_tra_ten_mon_con(ten_mon):
    """Kiểm tra món có trong thực đơn không.

    Args:
        ten_mon: Tên món người dùng nhập.

    Returns:
        bool: True nếu có món, False nếu không có.
    """
    return ten_mon.lower() in [mon.lower() for mon in THUC_DON]


def hien_thi_ket_qua(ten_mon, con_mon):
    """In kết quả chọn món.

    Args:
        ten_mon: Tên món người dùng nhập.
        con_mon: Kết quả từ hàm kiem_tra_ten_mon_con.

    Returns:
        str: Câu thông báo kết quả.
    """
    kq = f"Đã chọn: {ten_mon}" if con_mon else f"Không có món: {ten_mon}"
    print(kq)
    return kq
