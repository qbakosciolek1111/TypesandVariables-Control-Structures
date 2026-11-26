class BankAccount:
    def __init__(self, number):
        # keep only digits, so the number can be given with spaces
        self.number = number.replace(" ", "")
        self.balance = 0.0

    def deposit(self, amount):
        self.balance = round(self.balance + amount, 2)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds on the account")
        else:
            self.balance = round(self.balance - amount, 2)

    def format_number(self):
        # 26 digits: first 2, then 6 groups of 4
        digits = self.number
        groups = [digits[i:i + 4] for i in range(2, 26, 4)]
        return digits[:2] + " " + " ".join(groups)

    def display(self):
        balance_text = f"{self.balance:.2f}".replace(".", ",")
        print(f"Bank Account No: {self.format_number()}")
        print(f"Balance: PLN {balance_text}")