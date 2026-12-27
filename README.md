# LKBMMTLA — Chương trình chọn thực đơn

## 1. Mô tả bài toán
- **Mục tiêu:** Xây dựng chương trình giúp người dùng xem thực đơn, chọn món ăn trong danh sách (Phở, Bún chả, Cơm rang), kiểm tra món có còn hay không và xuất kết quả lựa chọn.
- **Đầu vào (Input):** Tên món ăn hoặc số thứ tự món người dùng nhập vào (trong 3 món: `Phở`, `Bún chả`, `Cơm rang`) cùng danh sách món hiện có.
- **Đầu ra (Output):** Thông báo trạng thái món ăn (còn/hết hoặc hợp lệ/không hợp lệ) và xác nhận món người dùng đã chọn.

## 2. Sơ đồ gọi hàm
```text
main() (điều phối chương trình)
 ├── hien_thi_thuc_don()          -> in ra thực đơn (Phở, Bún chả, Cơm rang)
 ├── kiem_tra_ten_mon_con()       -> kiểm tra món người dùng nhập có trong thực đơn không (khoi.py)
 └── hien_thi_ket_qua()           -> in ra thông báo xác nhận món đã chọn / báo hết món
