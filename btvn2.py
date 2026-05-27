shop_name = ''
product_name = ''
desc = ''
type = ''
search_list = ''

while True:
    print('''Hệ thống quản lý nội dung sản phầm Shopee
1. Nhập dl sp và xem báo cáo thống kê
2. Chuẩn hóa tên shop
3. Kiểm tra mã giảm giá hợp lệ
4. Tìm kiếm và thay thế từ khóa trong mô tả sp
5. Thoát chương trình''')

    choice = input('Mời bạn chọn chức năng (1-5): ')
    match choice:
        case '1':
            shop_name = input('Tên shop: ').strip()
            while shop_name == '':
                print('Tên shop không rỗng!')
                shop_name = input('Tên shop: ').strip()
            product_name = input('Tên sản phẩm: ').strip().title()
            desc = input('Mô tả sp: ').strip()
            while desc == '':
                print('Mô tả không rỗng!')
                desc = input('Mô tả sp: ').strip()
            type = input('Danh mục sp: ').strip().lower()
            search_list = input('Ds từ khóa tìm kiếm, cách nhau bởi dấu phẩy: ').strip()
            
            print()

            print(shop_name)
            print(product_name)
            print(desc)
            print(len(desc))
            print(type)
            print(search_list)
            print(len(search_list.split(',')))
            print(desc.lower())
            print(desc.upper())
            print()
        case '2':
            if not shop_name:
                print('Chưa nhập dl!')
            else:
                print(shop_name)
                new_shop_name = 'shop-'+shop_name.replace(' ', '-')
                print(new_shop_name)
            print()
        case '3':
            flag = True
            voucher = input('Nhập 1 mã giảm giá: ').strip()
            if voucher == '':
                flag = False
                message = 'Không được rỗng or chứa space!'
            elif not 6 <= len(voucher) <= 12:
                flag = False
                message = 'Độ dài từ 6 - 12 ký tự!'
            elif not voucher.isupper():
                flag = False
                message = 'Phải được viết hoa toàn bộ!'
            elif not voucher.isalnum():
                flag = False
                message = 'Chỉ được chứa chữ cái và chữ số!'
            elif not voucher.startswith('SALE'):
                print('Phải bắt đầu bằng "SALE"!')
            if not flag:
                print(f'Mã giảm giá không hợp lệ! ({message})')
            else: 
                print('Mã giảm giá hợp lệ!')
            print()
        case '4':
            if not desc:
                print('Chưa nhập dl!')
            else:
                key_word = input('Từ khóa cần tìm: ')
                replace_word = input('Từ khóa thay thế: ')
                if key_word in desc:
                    new_desc = desc.replace(key_word, replace_word)
                    print(new_desc)
                    print(f'Số lần từ khóa cần tìm xuất hiện trong mô tả sản phẩm: {desc.count(key_word)}')
                else:
                    print('Không tìm thấy!')
            print()
        case '5': 
            print('Thoát chương trình!')
            print
            break
        case _:
            print('Lựa chọn không hợp lệ!')

        
            

