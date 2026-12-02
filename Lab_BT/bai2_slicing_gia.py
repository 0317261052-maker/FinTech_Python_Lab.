# bai2_slicing_gia.py
# Danh sách giá đóng cửa của cổ phiếu VIC trong 10 phiên liên tiếp
vic_prices = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]

# 1. Trích xuất 4 phiên giao dịch đầu tiên
phien_dau = vic_prices[:4]

# 2. Trích xuất 4 phiên giao dịch gần nhất (sử dụng chỉ mục âm)
phien_cuoi = vic_prices[-4:]

# 3. Lấy dữ liệu giá của các phiên ở vị trí chỉ mục chẵn (0, 2, 4, 6, 8)
phien_chan = vic_prices[::2]

# 4. Tính giá trung bình và so sánh
tb_4_phien_cuoi = sum(phien_cuoi) / len(phien_cuoi)
tb_10_phien = sum(vic_prices) / len(vic_prices)

# In kết quả các mảng đã trích xuất
print("1. Giá 4 phiên đầu tiên:", phien_dau)
print("2. Giá 4 phiên gần nhất:", phien_cuoi)
print("3. Giá các phiên chỉ mục chẵn:", phien_chan)
print("-" * 45)
print(f"4. Giá trung bình 4 phiên gần nhất: {tb_4_phien_cuoi:,.0f} VNĐ")
print(f"   Giá trung bình toàn bộ 10 phiên: {tb_10_phien:,.0f} VNĐ")

if tb_4_phien_cuoi > tb_10_phien:
    print("   -> Kết luận: Giá trung bình 4 phiên gần nhất LỚN HƠN giá trung bình 10 phiên.")
elif tb_4_phien_cuoi < tb_10_phien:
    print("   -> Kết luận: Giá trung bình 4 phiên gần nhất NHỎ HƠN giá trung bình 10 phiên.")
else:
    print("   -> Kết luận: Hai mức giá trung bình BẰNG NHAU.")

