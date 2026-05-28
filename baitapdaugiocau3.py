inventory = 100
inventory = int(inventory)

while True:
    import_export = input("Nhập số lượng muốn xuất: ")
    import_export = int(import_export)

    if import_export < 0:
        print("Không nhập số âm vui lòng thử lại")
    elif import_export > inventory:
        print("Hàng tồn kho không đủ, vui lòng thử lại")
    else:
        inventory -= import_export
        print(f"Xuất kho thành công đã xuất: {import_export}")
        print(f"Hàng còn lại trong kho là: {inventory}")
        break