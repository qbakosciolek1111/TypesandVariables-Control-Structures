class TaxiRide:                        # klasa opisująca kurs taksówką
    def __init__(self, rate_per_km):   # konstruktor, przyjmuje stawkę za km
        self.rate_per_km = rate_per_km # zapisuje stawkę
        self.distance = 0              # dystans na start 0
        self.fare = 0                  # opłata na start 0

    def calculate_fare(self, distance):  # metoda licząca opłatę
        self.distance = distance       # zapisuje dystans w obiekcie
        self.fare = self.distance * self.rate_per_km  # opłata = dystans * stawka

    def print_receipt(self):           # nowa metoda drukująca paragon
        print('TAXI RECEIPT')          # nagłówek
        print('============')          # linia pod nagłówkiem
        print(f'Distance: {self.distance} km')            # dystans
        print(f'Rate:     €{self.rate_per_km:.2f} per km')  # stawka, :.2f = 2 miejsca po przecinku
        print(f'Fare:     €{self.fare:.2f}')              # opłata w tym samym formacie


def main():                            # program główny
    ride1 = TaxiRide(2)                # kurs 1, stawka 2 €/km
    ride2 = TaxiRide(2.5)              # kurs 2, stawka 2,5 €/km

    ride1.calculate_fare(12)           # kurs 1: 12 km, liczy opłatę
    ride2.calculate_fare(7.5)          # kurs 2: 7,5 km, liczy opłatę

    ride1.print_receipt()              # paragon kursu 1
    print()                            # pusta linia między paragonami
    ride2.print_receipt()              # paragon kursu 2

if __name__ == "__main__":
    main()