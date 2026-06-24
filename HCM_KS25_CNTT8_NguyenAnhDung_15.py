import enum
class BankAccount:
    def __init__(self, id, owner_name, bank_name, initital_balance, deposit_amount, withdraw_amount, transaction_fee):
        self.id = id
        self.owner_name = owner_name
        self.bank_name = bank_name
        self.initital_balance = initital_balance
        self.deposit_amount = deposit_amount
        self.withdraw_amount = withdraw_amount
        self.transaction_fee = transaction_fee

    def calculate_final_balance(self):
        self.final_balance = self.initital_balance + self.deposit_amount - self.withdraw_amount - self.transaction_fee

    def classify_balance(self):
        if self.final_balance < 0:
            self.balance_type = "Âm"

        elif self.final_balance < 5000000:
            self.balance_type = "Thấp"

        elif self.final_balance < 50000000:
            self.balance_type = "Trung bình"

        else:
            self.balance_type = "Cao"

class BankAccountManager:
    def __init__(self):
        self.accounts = []

    def add_account(self):
        id_inp = input("Nhập Mã tài khoản:").strip().upper()
        if(id_inp == ""):
            raise ValueError("Mã tài khoản không được rỗng")
            return

        for acc in self.accounts:
            if(id_inp == acc.id):
                raise ValueError("Mã tài khoản không được trùng")
                return
        
        owner_inp = input("Tên chủ tài khoản: ").strip().upper()
        if(owner_inp == ""):
            raise ValueError("Tên chủ tài khoản không được rỗng")
            return

        bank_name_inp = input("Tên ngân hàng:").strip().upper()
        if(bank_name_inp == ""):
            raise ValueError("Tên ngân hàng không được rỗng")
            return

        init_amount_inp = int(input("Số dư ban đầu: ").strip())
        if(init_amount_inp == "" or init_amount_inp < 0):
            raise ValueError("Số dư ban đầu phải là số hợp lệ")
            return

        deposit_amout_inp = int(input("Số tiền nạp: ").strip())
        if(deposit_amout_inp == "" or deposit_amout_inp < 0):
            raise ValueError("Số tiền nạp phải lớn hơn hoặc bằng 0")
            return

        withdraw_amount_inp = int(input("Số tiền rút: ").strip())
        if(withdraw_amount_inp == "" or withdraw_amount_inp < 0):
            raise ValueError("Số tiền rút phải lớn hơn hoặc bằng 0")
            return

        trans_fee_inp = int(input("Phí giao dịch: ").strip())
        if(trans_fee_inp == "" or trans_fee_inp < 0):
            raise ValueError("Phí giao dịch phải lớn hơn hoặc bằng 0")
            return

        new_acc = BankAccount(id_inp, owner_inp, bank_name_inp, init_amount_inp, deposit_amout_inp, withdraw_amount_inp, trans_fee_inp)
        new_acc.calculate_final_balance()
        new_acc.classify_balance()

        self.accounts.append(new_acc)

        print("Thêm tài khoản thành công!")


    def show_all(self):
        print("--- Hiển thị danh sách tài khoản ---")
        if len(self.accounts) > 0:
                    print("Mã tài khoản | Tên chủ tài khoản | Tên ngân hàng | Số dư ban đầu | Số tiền nạp | Số tiền rút | Phí giao dịch | Số dư cuối kỳ | Phân loại số dư")
                    for acc in self.accounts:
                        print(f"{acc.id} | {acc.owner_name} | {acc.bank_name} | {acc.initital_balance} | {acc.deposit_amount} | {acc.withdraw_amount} | {acc.transaction_fee} | {acc.final_balance} | {acc.balance_type}")

        else:
            print("Danh sách tài khoản đang rỗng!")

    def update_account(self):
        target_acc = input("Nhập mã tài khoản cần cập nhật: ").strip().upper()
        for acc in self.accounts:
            if(target_acc == acc.id):
                new_init_balance = int(input("Số dư ban đầu: ").strip())
                new_deposit_amount = int(input("Số tiền nạp: ").strip())
                new_withdraw_amount = int(input("Số tiền rút: ").strip())
                new_transaction_fee = int(input("Phí giao dịch: ").strip())

                acc.initital_balance = new_init_balance
                acc.deposit_amount = new_deposit_amount
                acc.withdraw_amount = new_withdraw_amount
                acc.transaction_fee = new_transaction_fee
                acc.calculate_final_balance()
                acc.classify_balance()
                
                print("Cập nhật tài khoản thành công!")

            else:
                print("Không tìm thấy tài khoản cần cập nhật!")



    def delete_account(self):
        target_acc = input("Nhập mã tài khoản cần xóa: ").strip().upper()
        for idx, acc in enumerate(self.accounts):
            if(target_acc == acc.id):
                input()
                confirm_choice = input("Bạn có chắc muốn xóa tài khoản này không? (Y/N) ").strip().upper()
                if(confirm_choice == "Y"):
                    self.accounts.pop(idx)
                    print("Xóa tài khoản thành công!")

                elif(confirm_choice == "N"):
                    print("hủy thao tác")
                    return

                else:
                    print("lựa chọn không hợp lệ")
            else:
                print("Không tìm thấy tài khoản cần xóa!")

    def search_account(self):
        flag = False
        search_key = input("Tìm kiếm theo tên chủ tài khoản hoặc tên ngân hàng: ").strip().upper()
        for acc in self.accounts:
            if(acc.bank_name == search_key or acc.owner_name == search_key):
                flag = True
                print(f"{acc.id} | {acc.owner_name} | {acc.bank_name} | {acc.initital_balance} | {acc.deposit_amount} | {acc.withdraw_amount} | {acc.transaction_fee} | {acc.final_balance} | {acc.balance_type}")

        if(not flag):
            print("Không tìm thấy tài khoản phù hợp!")

def menu():
    return ("""
        ================ MENU ================
        1. Hiển thị danh sách tài khoản
        2. Thêm tài khoản mới
        3. Cập nhật tài khoản
        4. Xóa tài khoản
        5. Tìm kiếm tài khoản
        6. Thoát
        =====================================
        Nhập lựa chọn của bạn:

    """)

bank_manager = BankAccountManager()

while True:
    choice = input(menu())

    if choice == "1":
        bank_manager.show_all()

    elif choice == "2":
        bank_manager.add_account()

    elif choice == "3":
        bank_manager.update_account()

    elif choice == "4":
        bank_manager.delete_account()

    elif choice == "5":
        bank_manager.search_account()

    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống quản lý tài khoản ngân hàng!")
        exit()

    else:
        print("Lựa chọn không hợp lệ")
