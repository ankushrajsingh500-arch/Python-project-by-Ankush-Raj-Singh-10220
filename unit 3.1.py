class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def init(self, acc_no, balance):
        self._acc_no = acc_no
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    def show(self):
        print("Account:", self._acc_no)
        print("Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate(acc_no):
        return len(str(acc_no)) == 10 and str(acc_no).isdigit()


accounts = {}

while True:
    print("\n1.Create Account")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Transfer")
    print("5.Show Account")
    print("6.Update Interest Rate")
    print("7.Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 1:
            acc = input("Enter 10 digit account number: ")
            if BankAccount.validate(acc) and acc not in accounts:
                balance = float(input("Enter balance: "))
                if balance < 0:
                    print("Invalid balance")
                    continue
                accounts[acc] = BankAccount(acc, balance)
                print("Account created")
            else:
                print("Invalid or duplicate account number")

        elif ch == 2:
            acc = input("Enter account number: ")
            if acc in accounts:
                amt = float(input("Enter amount: "))
                accounts[acc].deposit(amt)
            else:
                print("Account not found")

        elif ch == 3:
            acc = input("Enter account number: ")
            if acc in accounts:
                amt = float(input("Enter amount: "))
                accounts[acc].withdraw(amt)
            else:
                print("Account not found")

        elif ch == 4:
            a = input("Sender account: ")
            b = input("Receiver account: ")
            if a in accounts and b in accounts and a != b:
                amt = float(input("Enter amount: "))
                accounts[a].transfer(accounts[b], amt)
            else:
                print("Invalid accounts")

        elif ch == 5:
            acc = input("Enter account number: ")
            if acc in accounts:
                accounts[acc].show()
            else:
                print("Account not found")

        elif ch == 6:
            rate = float(input("Enter new interest rate: "))
            BankAccount.update_rate(rate)
            print("Interest rate updated")

        elif ch == 7:
            print("Total Accounts:", BankAccount.total_accounts)
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Enter valid input")