count_defective = 0
count_defective = int(count_defective)

while True:
    import_defective = input("Nhập số lượng hàng lỗi: ")
    import_defective = int(import_defective)

    if import_defective == -1:
        print("Thống kê hoàn tất")
        break

    else:
        count_defective += import_defective
    print(f"Tổng số hàng lỗi hôm nay là: {count_defective}")