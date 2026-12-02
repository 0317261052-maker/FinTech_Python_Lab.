# bai3_mutability.py
# Dữ liệu giá đóng cửa ban đầu (phiên thứ 3 bị lỗi bằng 0)
vnm_prices = [68000, 68500, 0, 69000, 70000]
print("Dữ liệu ban đầu:", vnm_prices)

# 1. Đính chính giá phiên thứ 3 (index 2) thành 68,200 nhờ tính chất Mutability
vnm_prices[2] = 68200

# 2. Cập nhật đồng thời 2 phiên cuối (index 3 và 4) bằng Slicing Assignment
vnm_prices[3:5] = [69500, 71000]  # Có thể viết gọn là vnm_prices[-2:] = [69500, 71000]
print("Dữ liệu sau khi cập nhật:", vnm_prices)

# 3. Kiểm tra ngưỡng giá mục tiêu ở phiên cuối cùng
muc_tieu = 70000
gia_phien_cuoi = vnm_prices[-1]

print("-" * 45)
if gia_phien_cuoi >= muc_tieu:
    print("CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
    print("TIẾP TỤC NẮM GIỮ")
