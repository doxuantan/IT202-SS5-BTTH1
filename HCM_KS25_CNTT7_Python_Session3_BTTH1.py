discount_price = 0
price = 0 
total = 0
choose = ""
while True:
    print('=== NGÂN HÀNG == ')
    print('1. Nhập số tiền: ')
    print('2. Tính số tiền giảm giá: ')
    print('3. Số tiền khách trả: ')
    print('=================')
    choose = int(input('Nhập lựa chọn của bạn: '))
    match choose:
        case 1:
            price = int(input('Nhập số tiền hóa đơn ban đầu: '))
        case 2:
            if price >= 500000:
               discount_price = price * 0.1
               print('Giảm giá thành công ')
            else:
               print('Không được giảm giá!')
               break
        case 3:
             print('=== Hóa đơn thanh toán RIKKEI STORE ===')
             print(f'Số tiền được giảm giá: {discount_price}VNĐ')
             total = price  - discount_price
             print(f'Tổng tiền khách phải trả: {total}VNĐ')
             break
        case _:
            print('Lựa chọn không hợp lệ!')
