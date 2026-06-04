# PHÂN TÍCH INPUT / OUTPUT CHI TIẾT
# DỮ LIỆU ĐẦU VÀO (INPUT):
# - Điều hướng: Các số từ 1 đến 7. Cần xử lý trường hợp người dùng nhập ngoài khoảng này.
# - Thông tin văn bản (account_id, customer_name): Cần loại bỏ khoảng trắng thừa ở hai đầu bằng .strip(). Riêng mã sổ cần viết hoa bằng .upper().
# - Thông tin số (balance, term_months, actual_months): Phải là số nguyên dương. Cần kiểm tra bằng .isdigit() và điều kiện lớn hơn 0.
# - Lãi suất (interest_rate): Là số thực dương. Xử lý chuỗi bằng cách xóa đi một dấu chấm (.) đầu tiên trước khi dùng .isdigit().
#
# DỮ LIỆU ĐẦU RA (OUTPUT):
# - Hiển thị danh sách sổ tiết kiệm theo định dạng chuẩn, dễ nhìn.
# - Báo lỗi cụ thể, rõ ràng để người dùng biết họ nhập sai ở đâu.
# - Trả về kết quả tính lãi suất và tổng tiền.

# ĐỀ XUẤT GIẢI PHÁP VÀ NGHIỆP VỤ
#
# CẤU TRÚC DỮ LIỆU:
# - Sử dụng một List để lưu trữ nhiều sổ tiết kiệm. Mỗi sổ là một Dictionary 
#   với các khóa: account_id, customer_name, balance, term_months, interest_rate, và status.
#
# XỬ LÝ NGHIỆP VỤ CỐT LÕI:
# - Kiểm tra trạng thái: Ở các chức năng Cập nhật (3), Tất toán (4), Tính lãi (5) 
#   và Rút trước hạn (6), quy tắc bắt buộc là phải tìm thấy mã sổ VÀ kiểm tra status. 
#   Nếu sổ đã đóng (closed), hệ thống phải từ chối các thao tác tiếp theo.
# - Tối ưu biến tham chiếu: Trong chức năng Cập nhật (3), nên tạo một biến 
#   account_to_update = account ngay khi tìm thấy sổ, và thực hiện thay đổi trực tiếp trên biến này.
#
# CÔNG THỨC TÍNH TOÁN:
# - Đến hạn: Tiền lãi = Số tiền gửi * (Lãi suất / 100) * (Kỳ hạn / 12)
# - Trước hạn: Nếu số tháng thực gửi < kỳ hạn, hệ thống tự động gán Lãi suất = 0.5 
#   trước khi áp dụng công thức trên.

# THIẾT KẾ THUẬT TOÁN (PSEUDOCODE MỞ RỘNG)
#
# KHỞI TẠO saving_accounts = Dữ liệu mẫu (List chứa Dictionary)
#
# BẮT ĐẦU VÒNG LẶP CHÍNH (while True):
#     HIỂN THỊ Menu các chức năng (1-7)
#     NHẬP lựa chọn từ người dùng
#
#     TRƯỜNG HỢP 1 (Xem danh sách):
#         LẶP qua saving_accounts và IN thông tin.
#
#     TRƯỜNG HỢP 2 (Mở sổ):
#         LẶP NHẬP mã sổ: KIỂM TRA không được trùng lặp.
#         LẶP NHẬP các thông tin khác: KIỂM TRA đúng định dạng (không rỗng, số > 0).
#         THÊM Dictionary mới vào List, gán status = "active".
#
#     TRƯỜNG HỢP 3 (Cập nhật):
#         NHẬP mã sổ cần tìm.
#         NẾU tìm thấy VÀ status là "active":
#             LẶP NHẬP thông tin mới (kiểm tra định dạng như Bước 2).
#             LƯU đè thông tin mới vào tài khoản đó.
#         NẾU tìm thấy NHƯNG status là "closed": CẢNH BÁO từ chối.
#         NẾU KHÔNG tìm thấy: CẢNH BÁO không tồn tại.
#
#     TRƯỜNG HỢP 4 (Tất toán):
#         NHẬP mã sổ cần tìm.
#         NẾU tìm thấy VÀ status là "active" -> GÁN status = "closed".
#         (Xử lý các cảnh báo tương tự Bước 3).
#
#     TRƯỜNG HỢP 5 (Tính lãi đến hạn):
#         NHẬP mã sổ cần tìm.
#         NẾU tìm thấy VÀ status là "active":
#             Áp dụng công thức tính lãi dự kiến.
#             IN kết quả tiền lãi và tổng tiền.
#
#     TRƯỜNG HỢP 6 (Rút trước hạn):
#         NHẬP mã sổ cần tìm.
#         NẾU tìm thấy VÀ status là "active":
#             NHẬP số tháng thực gửi (actual_months).
#             NẾU actual_months < term_months -> GÁN lãi suất áp dụng = 0.5.
#             NGƯỢC LẠI -> GIỮ NGUYÊN lãi suất gốc.
#             Áp dụng công thức tính lãi.
#             IN kết quả tiền lãi thực nhận và tổng tiền.
#
#     TRƯỜNG HỢP 7 (Thoát):
#         IN lời chào và THOÁT VÒNG LẶP (break).


saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    choice = input("Nhập lựa chọn: ")
    match choice:
        case "1":
            print("Danh sách sổ tiết kiệm:")
            for index, value in enumerate(saving_accounts,start=1):
                print(f"{index}. Mã sổ: {value['account_id']} | Khách hàng: {value['customer_name']} | Số tiền gửi: {value['balance']} | Kỳ hạn: {value['term_months']} tháng | Lãi suất: {value['interest_rate']}%/năm | Trạng thái: {value['status']}")
            print()
        case "2":
            while True:
                flag = False
                account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
                for index,value in enumerate(saving_accounts,start=0):
                    if account_id == value["account_id"]:
                        print("Mã sổ tiết kiệm đã tồn tại!")
                        flag = True
                if (not flag):
                    break
            while True:
                customer_name = input("Nhập tên khách hàng: ").strip()
                if not customer_name:
                    print("Tên khách hàng không được để trống")
                else:
                    break
            while True:
                balance = input("Nhập số tiền gửi: ")
                if balance.isdigit() and balance != "0":
                    balance = int(balance)
                    break
                else:
                    print("Số tiền gửi không hợp lệ")
            while True:
                term_months = input("Nhập kỳ hạn gửi theo tháng: ")
                if term_months.isdigit() and term_months != "0":
                    term_months = int(term_months)
                    break
                else:
                    print("Kỳ hạn không hợp lệ")
            while True:
                interest_rate = input("Nhập lãi suất năm: ")
                if interest_rate.replace(".", "", 1).isdigit() and float(interest_rate) > 0:
                    interest_rate = float(interest_rate)
                    break
                else:
                    print("Lãi suất không hợp lệ!")
            saving_accounts.append( {
                                        "account_id": account_id,
                                        "customer_name": customer_name,
                                        "balance": balance,
                                        "term_months": term_months,
                                        "interest_rate": interest_rate,
                                        "status": "active"
                                    })
        case "3":
            while True:
                is_found = False
                is_active = False
                account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
                for index,value in enumerate(saving_accounts,start=0):
                    if account_id == value["account_id"]:
                        is_found = True
                        if value["status"] == "active":
                            is_active = True
                            account_to_update = account_id 
                if not is_found:
                    print("Không tìm thấy mã sổ tiết kiệm!")
                elif not is_active:
                    print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                else:
                    break
            if account_to_update is not None:
                while True:
                    new_customer_name = input("Nhập tên khách hàng mới: ").strip()
                    if not new_customer_name:
                        print("Tên khách hàng không được để trống")
                    else:
                        value["customer_name"] = new_customer_name
                        break
                while True:
                    new_balance = input("Nhập số tiền gửi mới: ")
                    if new_balance.isdigit() and new_balance != "0":
                        new_balance = int(new_balance)
                        value["balance"] = new_balance
                        break
                    else:
                        print("Số tiền gửi không hợp lệ")
                while True:
                    new_term_months = input("Nhập kỳ hạn mới theo tháng: ")
                    if new_term_months.isdigit() and new_term_months != "0":
                        new_term_months = int(new_term_months)
                        value["term_months"] = new_term_months
                        break
                    else:
                        print("Kỳ hạn không hợp lệ")
                while True:
                    new_interest_rate = input("Nhập lãi suất năm mới: ")
                    if new_interest_rate.replace(".", "", 1).isdigit() and float(new_interest_rate) > 0:
                        new_interest_rate = float(new_interest_rate)
                        value["interest_rate"] = new_interest_rate
                        break
                    else:
                        print("Lãi suất không hợp lệ!")
        case "4":
            account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            is_found = False           
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    is_found = True
                    if account["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        account["status"] = "closed"
                    break           
            if not is_found:
                print("Không tìm thấy mã sổ tiết kiệm")
        case "5":
            account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            is_found = False            
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    is_found = True
                    if account["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        interest = account["balance"] * (account["interest_rate"] / 100) * (account["term_months"] / 12)
                        total = account["balance"] + interest                        
                        print(f"Khách hàng: {account['customer_name']}")
                        print(f"Tiền lãi dự kiến khi đến hạn: {interest}")
                        print(f"Tổng tiền nhận khi đến hạn: {total}")
                    break                    
            if not is_found:
                print("Không tìm thấy mã sổ tiết kiệm")
        case "6":
            account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            is_found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    is_found = True
                    if account["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        while True:
                            actual_months = input("Nhập số tháng thực gửi: ")
                            if actual_months.isdigit() and int(actual_months) > 0:
                                actual_months = int(actual_months)
                                break
                            else:
                                print("Số tháng thực gửi không hợp lệ!")       
                        if actual_months < account["term_months"]:
                            applied_rate = 0.5
                        else:
                            applied_rate = account["interest_rate"]
                        real_interest = account["balance"] * (applied_rate / 100) * (actual_months / 12)
                        real_total = account["balance"] + real_interest
                        print(f"Tiền lãi thực nhận: {real_interest}")
                        print(f"Tổng tiền thực nhận: {real_total}")
                    break   
            if not is_found:
                print("Không tìm thấy mã sổ tiết kiệm")

        case "7":
            print("Đã thoát chương trình!")
            break 
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")