# main.py
from bank_account import BankAccount


def main():
    account = BankAccount("12 3456 5555 9090 1111 0000 7722")  # 1. tworzy konto
    account.display()                  # 2. saldo 0,00
    account.deposit(25.30)             # 3. wpłata 25,30
    account.display()                  # 4. saldo 25,30
    account.withdraw(31.70)            # 5. za mało środków, komunikat
    account.display()                  # 6. saldo bez zmian
    account.withdraw(14)               # 7. wypłata 14
    account.display()                  # 8. saldo 11,30

if __name__ == "__main__":
    main()