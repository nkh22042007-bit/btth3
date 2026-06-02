delivery_note = ""

while True:
    try:
        choice = int(input("""
+==============================================================+
|        HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS       |
+==============================================================+
| 1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê              |
| 2. Chuẩn hóa mã đơn hàng                                      |
| 3. Ẩn số điện thoại khách hàng                                |
| 4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng        |
| 5. Thoát chương trình                                         |
+==============================================================+
> Mời bạn chọn chức năng (1-5): """))

        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue

        match choice:
            case 1:
                sender_name = input("Nhập tên người gửi: ").strip()
                sender_phone = input("Nhập số điện thoại người gửi: ").strip()
                pickup_address = input("Nhập địa chỉ lấy hàng: ").strip()
                receiver_name = input("Nhập tên người nhận: ").strip()
                receiver_phone = input("Nhập số điện thoại người nhận: ").strip()
                delivery_address = input("Nhập địa chỉ giao hàng: ").strip()
                delivery_note = input("Nhập ghi chú giao hàng: ").strip()

                if not sender_name:
                    print("Tên người gửi không được bỏ trống")
                    continue
                if not sender_phone:
                    print("Số điện thoại người gửi không được bỏ trống")
                    continue
                if not pickup_address:
                    print("Địa chỉ lấy hàng không được bỏ trống")
                    continue
                if not receiver_name:
                    print("Tên người nhận không được bỏ trống")
                    continue
                if not receiver_phone:
                    print("Số điện thoại người nhận không được bỏ trống")
                    continue
                if not delivery_address:
                    print("Địa chỉ giao hàng không được bỏ trống")
                    continue
                if not delivery_note:
                    print("Ghi chú giao hàng không được bỏ trống")
                    continue

                sender_name = sender_name.title()
                receiver_name = receiver_name.title()
                pickup_address = " ".join(pickup_address.split())
                delivery_address = " ".join(delivery_address.split())

                print("\n===== BÁO CÁO THỐNG KÊ ĐƠN HÀNG =====")
                print(f"Tên người gửi              : {sender_name}")
                print(f"Tên người nhận             : {receiver_name}")
                print(f"Địa chỉ lấy hàng           : {pickup_address}")
                print(f"Địa chỉ giao hàng          : {delivery_address}")
                print(f"Ghi chú giao hàng          : {delivery_note}")
                print(f"Độ dài ghi chú             : {len(delivery_note)} ký tự")
                print(f"Số lượng từ trong ghi chú  : {len(delivery_note.split())}")
                print(f"Ghi chú dạng chữ thường    : {delivery_note.lower()}")
                print(f"Ghi chú dạng chữ hoa       : {delivery_note.upper()}")

            case 2:
                order_id = input("Nhập mã đơn hàng ban đầu: ").strip().upper()

                if not order_id:
                    print("Mã đơn hàng không được bỏ trống")
                    continue

                if not order_id.startswith("GRAB-"):
                    order_id = "GRAB-" + order_id

                order_id = "-".join(order_id.split())

                print(f"Mã đơn hàng sau chuẩn hóa: {order_id}")

            case 3:
                sender_phone = input("Nhập số điện thoại người gửi: ").strip()
                receiver_phone = input("Nhập số điện thoại người nhận: ").strip()

                if not sender_phone:
                    print("Số điện thoại người gửi không được bỏ trống")
                    continue
                if not receiver_phone:
                    print("Số điện thoại người nhận không được bỏ trống")
                    continue

                if not sender_phone.isdigit() or not receiver_phone.isdigit():
                    print("Số điện thoại không hợp lệ")
                    continue

                if len(sender_phone) != 10 or len(receiver_phone) != 10:
                    print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                    continue

                hidden_sender_phone = sender_phone[:3] + "*" * 5 + sender_phone[-2:]
                hidden_receiver_phone = receiver_phone[:3] + "*" * 5 + receiver_phone[-2:]

                print("\n===== THÔNG TIN ĐÃ ẨN =====")
                print(f"SĐT người gửi  : {hidden_sender_phone}")
                print(f"SĐT người nhận : {hidden_receiver_phone}")

            case 4:
                if not delivery_note:
                    print("Chưa có ghi chú giao hàng để tìm kiếm")
                    continue

                find_keyword = input("Nhập từ khóa cần tìm: ").strip()
                replace_keyword = input("Nhập từ khóa thay thế: ").strip()

                if not find_keyword:
                    print("Từ khóa cần tìm không được bỏ trống")
                    continue

                keyword_count = delivery_note.count(find_keyword)

                if keyword_count == 0:
                    print("Không tìm thấy từ khóa trong ghi chú giao hàng")
                    continue

                new_delivery_note = delivery_note.replace(find_keyword, replace_keyword)

                print("\n===== KẾT QUẢ THAY THẾ =====")
                print(f"Số lần từ khóa xuất hiện: {keyword_count}")
                print(f"Ghi chú sau khi thay thế: {new_delivery_note}")

            case 5:
                print("Đã thoát chương trình.")
                break

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")