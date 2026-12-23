# Bài 7: Phân tích Danh mục Cổ phiếu (Portfolio Analysis)
portfolio = {"FPT": 2000, "MWG": 3500, "HPG": 10000}
market_prices = {"FPT": 135000, "MWG": 52000, "HPG": 28500}
total = 0
max_value = 0
max_stock = ""
for ma, sl in portfolio.items():
    value = sl * market_prices[ma]
    total += value
    if value > max_value:
        max_value = value
        max_stock = ma
print("Tổng giá trị:", total)
print("Cổ phiếu lớn nhất:", max_stock)
print("Giá trị:", max_value)