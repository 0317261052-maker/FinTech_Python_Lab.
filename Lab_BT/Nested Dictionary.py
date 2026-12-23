atm_db = {
"112233": {"pin": "1234", "balance": 5000000},
"998877": {"pin": "0000", "balance": 150000}
}
stk = input("Nhập số tài khoản: ")
pin = input("Nhập mã PIN: ")
if stk not in atm_db or atm_db[stk]["pin"] != pin:
    print("Đăng nhập thất bại!")
else:
    tien = int(input("Nhập số tiền cần rút: "))
    so_du = atm_db[stk]["balance"]
if tien > 0 and tien % 50000 == 0 and tien <= so_du:
    atm_db[stk]["balance"] -= tien
    print("Rút tiền thành công !")
    print("Số dư mới:", atm_db[stk]["balance"])
else:
    print("Số tiền rút không hợp lệ!")