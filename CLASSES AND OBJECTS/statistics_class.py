# statistics_class.py
class Statistics:                      # klasa zbioru liczb
    def __init__(self):
        self.numbers = []              # pusta lista liczb

    def add_number(self, number):      # dodaje liczbę
        self.numbers.append(number)

    def display_numbers(self):         # wypisuje wszystkie liczby
        print("Numbers:", " ".join(str(n) for n in self.numbers))  # str() zamienia liczby na tekst, join skleja ze spacją

    def maximum(self):
        return max(self.numbers)       # największa liczba

    def minimum(self):
        return min(self.numbers)       # najmniejsza liczba

    def mean(self):
        return sum(self.numbers) / len(self.numbers)  # suma podzielona przez liczbę elementów

    def median(self):
        sorted_numbers = sorted(self.numbers)  # sortuje rosnąco
        n = len(sorted_numbers)        # liczba elementów
        middle = n // 2                # indeks środka (dzielenie całkowite)
        if n % 2 == 1:                 # nieparzysta liczba elementów
            return sorted_numbers[middle]  # środkowy element
        return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2  # średnia dwóch środkowych

    def print_statistics(self):        # wypisuje wszystkie statystyki
        print(f"Minimum: {self.minimum()}")
        print(f"Maximum: {self.maximum()}")
        print(f"Mean:    {self.mean():.2f}")
        print(f"Median:  {self.median()}")