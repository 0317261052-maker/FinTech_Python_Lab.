# btvn_fraud_detection.py
logs = [
    ("08:00:00", "Thành công", "192.168.1.1"),
    ("08:05:12", "Thất bại", "113.190.23.5"),
    ("08:05:15", "Thất bại", "113.190.23.5"),
    ("08:05:20", "Thất bại", "113.190.23.5"),
    ("09:15:00", "Thành công", "192.168.1.1")
]

# Yêu cầu 1: Lọc danh sách IP đăng nhập thất bại
failed_ips = [log[2] for log in logs if log[1] == "Thất bại"]

print("Danh sách IP đăng nhập thất bại:", failed_ips)

# Yêu cầu 2: Kiểm tra số lần đăng nhập thất bại
failed_count = len(failed_ips)

if failed_count >= 3:
    print("TÀI KHOẢN BỊ KHÓA TẠM THỜI DO ĐĂNG NHẬP SAI NHIỀU LẦN!")
else:
    print("Đăng nhập an toàn.")
