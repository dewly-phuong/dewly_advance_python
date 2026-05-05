class BankAccount:
    def __init__(self, balance: float):
        self.balance = balance

    def __str__(self):
        return f"Balance: {self.balance}"

    def deposit(self, amount: float):
        print("Deposit ...")
        if amount > 0:
            self.balance += amount
            print(f"Deposit succeed!\nBalance: {self.balance}")
        else :
            print(f"Deposit failed!\nBalance: {self.balance}")

    def withdraw(self, amount: float):
        print("Withdraw ...")
        if 0 < amount < self.balance:
            self.balance -= amount
            print(f"Withdraw succeed!\nBalance: {self.balance}")
        else :
            print(f"Withdraw failed!\nBalance: {self.balance}")

    def get_balance(self):
        print("Get balance ...")
        print(f"Balance: {self.balance}")

class SavingAccount(BankAccount):
    def __init__(self, balance: float, limit: float):
        BankAccount.__init__(self, balance)
        self.limit = limit

    def interest_rate(self):
        print("Interest rate ...")
        if 0 < self.balance <= 10000000:
            interest_rate = 0.05
        else:
            interest_rate = 0.08
        print(f"Interest rate: {interest_rate*100}%")


    def withdraw(self, amount):
        if 0 < amount < self.balance:
            if amount <= self.limit:
                self.balance -= amount
                self.limit -= amount
                print(f"Withdraw succeed!\nBalance: {self.balance}")
            else:
                print(f"Your account is over limit!\nBalance: {self.balance}")
        else:
            print(f"Withdraw failed!\nBalance: {self.balance}")

user_a = BankAccount(10000000)
user_a.get_balance()
user_a.deposit(5000000)
user_a.withdraw(100000)

user_b = SavingAccount(10000000, 5000000)
user_b.get_balance()
user_b.deposit(5000000)
user_b.withdraw(5000000)
user_b.interest_rate()
user_b.withdraw(5000000)

