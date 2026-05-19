'''
Phân Tích & Thiết Kế Giải Pháp

1. Phân tích Input / Output
    Dữ liệu đầu vào (Input):
        Hệ thống lặp lại quy trình nhập liệu đúng $3$ lần cho $3$ nhân sự.
    Mỗi lượt yêu cầu nhập $3$ thông tin qua CLI:
        employee_id (Mã nhân viên): Kiểu chuỗi (str).
        full_name (Họ và tên): Kiểu chuỗi (str).
        department (Phòng ban): Kiểu chuỗi (str).
    Dữ liệu đầu ra (Output):
        Trường hợp hợp lệ: In ra Phiếu Hồ sơ Điện tử định dạng đẹp mắt, rõ ràng.
        Trường hợp dính Edge Cases: In ra thông báo cảnh báo đỏ: [CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!
        Hủy bỏ tạo hồ sơ cho nhân viên này. và lập tức chuyển sang người kế tiếp mà không in phiếu.
    Xử lý Edge Cases (Bẫy dữ liệu)
        Để xử lý triệt để cả hai bẫy dữ liệu Bỏ trống (Empty String) và Dữ liệu rác (Khoảng trắng), chúng ta sẽ sử dụng phương thức .strip() trong Python.
        Phương thức này sẽ loại bỏ toàn bộ khoảng trắng ở đầu và cuối chuỗi.
        Nếu một chuỗi chỉ toàn khoảng trắng (ví dụ: "   "), sau khi .strip() nó sẽ trở thành chuỗi rỗng "". Điều kiện kiểm tra sẽ là: if not employee_id.strip() or not full_name.strip():
'''
print("=== HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ TỰ ĐỘNG ===")

TOTAL_NEW_EMPLOYEES = 3

for i in range(1, TOTAL_NEW_EMPLOYEES + 1):
    print(f"\n [LƯỢT {i}/{TOTAL_NEW_EMPLOYEES}] VUI LÒNG NHẬP THÔNG TIN:")

    employee_id = input("1. Nhập Mã nhân viên (ví dụ: NV001): ")
    full_name = input("2. Nhập Họ và tên nhân viên: ")
    department = input("3. Nhập Phòng ban công tác: ")

    if not employee_id.strip() or not full_name.strip():
        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        print("-" * 50)
        continue  
        
    print("\n" + "="*15 + " PHIẾU HỒ SƠ ĐIỆN TỬ " + "="*15)
    print(f"1.Mã nhân viên : {employee_id.strip().upper()}")
    print(f"2.Họ và tên    : {full_name.strip().title()}")
    print(f"3.Phòng ban    : {department.strip()}")
    print("=" * 51)
    print("-> Hệ thống: Tạo tài khoản nội bộ và Email thành công!")
    print("-" * 50)

print("\n[HOÀN THÀNH] Đã xử lý xong danh sách nhân sự ngày hôm nay. Hệ thống đóng.")