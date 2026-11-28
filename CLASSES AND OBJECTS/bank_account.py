# bank_account.py
class BankAccount:                     # klasa konta bankowego
    def __init__(self, number):
        self.number = number.replace(" ", "")  # usuwa spacje z numeru
        self.balance = 0.0             # saldo początkowe 0

    def deposit(self, amount):         # wpłata
        self.balance = round(self.balance + amount, 2)  # dodaje i zaokrągla do 2 miejsc

    def withdraw(self, amount):        # wypłata
        if amount > self.balance:      # za mało środków
            print("Insufficient funds on the account")
        else:
            self.balance = round(self.balance - amount, 2)  # odejmuje i zaokrągla

    def format_number(self):           # formatuje numer: 2 cyfry + 6 grup po 4
        digits = self.number
        groups = [digits[i:i + 4] for i in range(2, 26, 4)]  # wycina grupy po 4 cyfry od pozycji 2
        return digits[:2] + " " + " ".join(groups)  # skleja: pierwsze 2 cyfry i grupy ze spacjami

    def display(self):                 # wypisuje numer i saldo
        balance_text = f"{self.balance:.2f}".replace(".", ",")  # 2 miejsca, kropka na przecinek
        print(f"Bank Account No: {self.format_number()}")
        print(f"Balance: PLN {balance_text}")