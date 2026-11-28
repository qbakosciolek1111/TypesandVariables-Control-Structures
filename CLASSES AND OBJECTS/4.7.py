# main.py
from statistics_class import Statistics


def main():
    stats = Statistics()               # tworzy obiekt

    count = int(input("How many numbers? "))  # input() czyta tekst, int() zamienia na liczbę całkowitą
    for i in range(count):             # powtarza count razy
        number = float(input(f"Number {i + 1}: "))  # czyta liczbę i zamienia na float
        stats.add_number(number)       # dodaje do listy

    stats.display_numbers()            # wypisuje liczby
    stats.print_statistics()           # wypisuje statystyki

if __name__ == "__main__":
    main()