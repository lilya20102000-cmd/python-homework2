class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Баланс:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Знято", amount)
        else:
            print("Недостатньо коштів")


account = BankAccount("12345", 1000)
account.deposit(500)
account.withdraw(300)
