total_stock = input("Nhập vào số lượng tồn kho: ")
total_stock = int(total_stock)

if total_stock >= 50:
    print(f"Tình trạng: kho hàng đầy - số lượng hiện tại: {total_stock}")
elif 10 <= total_stock <= 50:
    print(f"Tình trạng: an toàn - số lượng hiện tại: {total_stock}")
else:
    print(f"Tình trạng: kho sắp hết - số lượng hiện tại: {total_stock}")
