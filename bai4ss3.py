while True:
    so_luong = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if so_luong > 0:
        print("Ghi nhận thành công:", so_luong, "nhân sự mới.")
        break
    else:
        print("Lỗi: Số lượng phải lớn hơn 0. Vui lòng nhập lại.")
