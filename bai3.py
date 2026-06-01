note = ""

while True:
    print("\n" + "="*50)
    print("HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")
    print("="*50)
    
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    match choice:
        case "1":
            sender_name = input("Nhập tên người gửi: ")
            if len(sender_name.strip()) == 0:
                print("-> Tên người gửi không được bỏ trống")
                continue
                
            sender_phone = input("Nhập số điện thoại người gửi: ")
            if len(sender_phone.strip()) == 0:
                print("-> Số điện thoại người gửi không được bỏ trống")
                continue
                
            pickup_address = input("Nhập địa chỉ lấy hàng: ")
            if len(pickup_address.strip()) == 0:
                print("-> Địa chỉ lấy hàng không được bỏ trống")
                continue
                
            receiver_name = input("Nhập tên người nhận: ")
            if len(receiver_name.strip()) == 0:
                print("-> Tên người nhận không được bỏ trống")
                continue
                
            receiver_phone = input("Nhập số điện thoại người nhận: ")
            if len(receiver_phone.strip()) == 0:
                print("-> Số điện thoại người nhận không được bỏ trống")
                continue
                
            delivery_address = input("Nhập địa chỉ giao hàng: ")
            if len(delivery_address.strip()) == 0:
                print("-> Địa chỉ giao hàng không được bỏ trống")
                continue
                
            note_input = input("Nhập ghi chú giao hàng: ")
            if len(note_input.strip()) == 0:
                print("-> Ghi chú giao hàng không được bỏ trống")
                continue
                
            note = note_input.strip()
            
            print("\n--- BÁO CÁO THỐNG KÊ ---")
            print(f"Tên người gửi: {sender_name.strip().title()}")
            print(f"Tên người nhận: {receiver_name.strip().title()}")
            print(f"Địa chỉ lấy hàng: {pickup_address.strip()}")
            print(f"Địa chỉ giao hàng: {delivery_address.strip()}")
            print(f"Ghi chú giao hàng: {note}")
            print(f"Độ dài ghi chú giao hàng: {len(note)}")
            
            if len(note) > 0:
                word_count = note.count(" ") + 1
            else:
                word_count = 0
            print(f"Số lượng từ trong ghi chú: {word_count}")
            
            print(f"Ghi chú (chữ thường): {note.lower()}")
            print(f"Ghi chú (chữ hoa): {note.upper()}")
            
        case "2":
            order_code = input("Nhập mã đơn hàng: ")
            
            if len(order_code.strip()) == 0:
                print("-> Mã đơn hàng không được bỏ trống")
                continue
            
            print(f"Mã đơn hàng ban đầu: \"{order_code}\"")
            
            normalized_code = order_code.strip().upper()
            normalized_code = normalized_code.replace(" ", "-")
            
            if not normalized_code.startswith("GRAB-"):
                normalized_code = "GRAB-" + normalized_code
                
            print(f"Mã đơn hàng sau khi chuẩn hóa: \"{normalized_code}\"")
            
        case "3":
            phone_input = input("Nhập số điện thoại cần ẩn: ")
            
            if len(phone_input.strip()) == 0:
                print("-> Lỗi: Số điện thoại không được bỏ trống")
            elif not phone_input.isdigit():
                print("-> Lỗi: Số điện thoại không hợp lệ (Chỉ được chứa chữ số)")
            elif len(phone_input) != 10:
                print("-> Lỗi: Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            else:
                hidden_phone = phone_input[:3] + "*****" + phone_input[-2:]
                print(f"Số điện thoại sau khi ẩn: {hidden_phone}")
                
        case "4":
            if len(note) == 0:
                print("-> Lỗi: Chưa có ghi chú giao hàng để tìm kiếm")
                continue
                
            print(f"Ghi chú đơn hàng hiện tại: {note}")
            find_word = input("Từ khóa cần tìm: ")
            
            if len(find_word.strip()) == 0:
                print("-> Lỗi: Từ khóa không được bỏ trống")
                continue
                
            replace_word = input("Từ khóa thay thế: ")
            
            count_word = note.count(find_word)
            
            if count_word > 0:
                note = note.replace(find_word, replace_word)
                print(f"Số lần xuất hiện của từ khóa: {count_word}")
                print(f"Ghi chú đơn hàng sau khi thay thế:\n{note}")
            else:
                print("-> Không tìm thấy từ khóa cần tìm trong ghi chú.")
                
        case "5":
            print("Thoát chương trình")
            break
            
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")



# 1. Phân tích Input/Output:
# - Dữ liệu đầu vào (Input):
#   + Lựa chọn menu (String).
#   + Các thông tin đơn hàng: Tên người gửi, SĐT, Địa chỉ, Người nhận, Ghi chú (String).
#   + Mã đơn hàng, Từ khóa tìm kiếm và thay thế (String).
# - Dữ liệu đầu ra (Output):
#   + Chuỗi dữ liệu đã được chuẩn hóa (viết hoa, cắt khoảng trắng, ẩn SĐT, format mã đơn).
#   + Các thông báo lỗi nếu dữ liệu vi phạm điều kiện của 6 Bẫy dữ liệu (Edge Cases).

# 2. Đề xuất giải pháp:
# - Cấu trúc chương trình: Sử dụng vòng lặp vô hạn `while True` và khối lệnh `match...case` để điều hướng các lựa chọn menu.
# - Bẫy dữ liệu: Xử lý bằng câu lệnh điều kiện `if/elif` và `continue` để bắt lỗi rỗng hoặc sai định dạng.
# - Xử lý chuỗi (String methods):
# .strip() để xóa khoảng trắng thừa ở hai đầu.
# .title(), .upper(), .lower() để chuyển đổi định dạng chữ cái.
# .count(" ") + 1 để tính số lượng từ trong ghi chú.
# .replace(" ", "-") để thay thế khoảng trắng bằng gạch ngang.
# .startswith("GRAB-") để kiểm tra tiền tố mã đơn.
# .isdigit() để kiểm tra tính hợp lệ của số điện thoại.
# Slicing (cắt chuỗi) phone[:3] và phone[-2:] để ẩn 5 số ở giữa.

# 3. Thiết kế thuật toán (Luồng chương trình):
# BƯỚC 1: Khởi tạo biến note rỗng ở đầu chương trình.
# BƯỚC 2: Mở vòng lặp while True và in giao diện Menu. Lấy input từ người dùng.
# BƯỚC 3: match input:
# - case "1": Nhập dữ liệu -> Check rỗng từng trường (Bẫy 1). In báo cáo và lưu ghi chú.
# - case "2": Nhập mã đơn -> Check rỗng (Bẫy 1) -> Xóa khoảng trắng, chuyển chữ hoa, nối "GRAB-" nếu thiếu, replace khoảng trắng giữa -> In ra.
# - case "3": Nhập SĐT -> Check rỗng (Bẫy 1), check isdigit (Bẫy 2), check len == 10 (Bẫy 3). Nếu qua hết thì in SĐT dạng ẩn.
# - case "4": Check note rỗng (Bẫy 4) -> Nhập từ khóa -> count() -> replace() -> In kết quả.
# - case "5": Thoát chương trình (break).
# - case _: In thông báo lỗi nhập sai menu (Bẫy 5 & 6).
