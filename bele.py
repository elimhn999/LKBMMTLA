THUC_DON = ["Phở", "Bún chả", "Cơm rang"]


def hien_thi_thuc_don():
    """In danh sách món ăn ra màn hình.

    Args:
        Không có.

    Returns:
        None: Chỉ in thực đơn, không trả về giá trị.
    """
    print(THUC_DON)


def nhap_lua_chon_mon():
    """Nhận tên món người dùng nhập.

    Args:
        Không có.

    Returns:
        str: Tên món người dùng vừa nhập.
    """
    return input("Chọn món (Phở / Bún chả / Cơm rang): ").strip()
