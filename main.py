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
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit() or int(choice) < 1 or int(choice) > 7:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    choice = int(choice)

    if choice == 1:
        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("Danh sách sổ tiết kiệm:")
            count = 1
            for account in saving_accounts:
                print(
                    f"{count}. Mã sổ: {account['account_id']} | "
                    f"Khách hàng: {account['customer_name']} | "
                    f"Số tiền gửi: {account['balance']} | "
                    f"Kỳ hạn: {account['term_months']} tháng | "
                    f"Lãi suất: {account['interest_rate']}%/năm | "
                    f"Trạng thái: {account['status']}"
                )
                count += 1

    elif choice == 2:
        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()

        found = False

        for account in saving_accounts:
            if account["account_id"] == account_id:
                found = True
                break

        if found:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue

        customer_name = input("Nhập tên khách hàng: ").strip()

        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue

        try:
            balance = int(input("Nhập số tiền gửi: "))
            term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        if balance <= 0 or term_months <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        try:
            interest_rate = float(input("Nhập lãi suất năm: "))
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue

        if interest_rate <= 0:
            print("Lãi suất không hợp lệ!")
            continue

        saving_accounts.append(
            {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": balance,
                "term_months": term_months,
                "interest_rate": interest_rate,
                "status": "active"
            }
        )

        print("Mở sổ tiết kiệm thành công!")

    elif choice == 3:
        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

        account_index = -1

        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == account_id:
                account_index = i
                break

        if account_index == -1:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue

        if saving_accounts[account_index]["status"] == "closed":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            continue

        customer_name = input("Nhập tên khách hàng mới: ").strip()

        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue

        try:
            balance = int(input("Nhập số tiền gửi mới: "))
            term_months = int(input("Nhập kỳ hạn mới theo tháng: "))
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        if balance <= 0 or term_months <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        try:
            interest_rate = float(input("Nhập lãi suất năm mới: "))
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue

        if interest_rate <= 0:
            print("Lãi suất không hợp lệ!")
            continue

        saving_accounts[account_index]["customer_name"] = customer_name
        saving_accounts[account_index]["balance"] = balance
        saving_accounts[account_index]["term_months"] = term_months
        saving_accounts[account_index]["interest_rate"] = interest_rate

        print("Cập nhật sổ tiết kiệm thành công!")

    elif choice == 4:
        account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()

        found = False

        for account in saving_accounts:
            if account["account_id"] == account_id:
                account["status"] = "closed"
                found = True
                break

        if found:
            print("Tất toán sổ tiết kiệm thành công!")
        else:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == 5:
        account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

        found = False

        for account in saving_accounts:
            if account["account_id"] == account_id:
                found = True

                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                else:
                    interest = (
                        account["balance"]
                        * account["interest_rate"]
                        / 100
                        * account["term_months"]
                        / 12
                    )

                    total = account["balance"] + interest

                    print("Tiền lãi dự kiến:", interest)
                    print("Tổng tiền nhận khi đến hạn:", total)

                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == 6:
        account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

        found = False

        for account in saving_accounts:
            if account["account_id"] == account_id:
                found = True

                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break

                try:
                    actual_months = int(input("Nhập số tháng thực gửi: "))
                except ValueError:
                    print("Số tháng thực gửi không hợp lệ!")
                    break

                if actual_months <= 0:
                    print("Số tháng thực gửi không hợp lệ!")
                    break

                if actual_months < account["term_months"]:
                    rate = 0.5
                    print("Khách hàng rút trước hạn")
                else:
                    rate = account["interest_rate"]
                    print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

                interest = (
                    account["balance"]
                    * rate
                    / 100
                    * actual_months
                    / 12
                )

                total = account["balance"] + interest

                print("Tiền lãi thực nhận:", interest)
                print("Tổng tiền thực nhận:", total)

                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm")

    else:
        print("Thoát chương trình!")
        break