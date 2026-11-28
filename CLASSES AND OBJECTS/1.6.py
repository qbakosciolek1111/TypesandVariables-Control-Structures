class Phone():                         # klasa telefonu
    def __init__(self, brand, model, battery_level):  # konstruktor
        self.brand = brand             # stan: marka
        self.model = model             # stan: model
        self.battery_level = battery_level  # stan: bateria w procentach
        self.is_on = False             # stan: telefon wyłączony
        self.volume = 5                # stan: głośność

    def turn_on(self):                 # zachowanie: włączenie
        self.is_on = True              # zmienia stan na włączony
        print(f"{self.brand} {self.model} is turned on.")

    def turn_off(self):                # zachowanie: wyłączenie
        self.is_on = False
        print(f"{self.brand} {self.model} is turned off.")

    def call(self, number):            # zachowanie: dzwonienie
        if self.is_on:                 # dzwonić można tylko włączonym
            print(f"Calling {number}...")
            self.battery_level -= 2    # zmniejsza baterię o 2
        else:
            print("Cannot call, the phone is turned off.")

    def charge(self, percent):         # zachowanie: ładowanie
        self.battery_level = min(100, self.battery_level + percent)  # min() nie pozwala przekroczyć 100
        print(f"Charging... battery level: {self.battery_level}%")

    def show_properties(self):         # wypisuje wszystkie właściwości
        print("PHONE PROPERTIES")
        print("================")
        print(f"Brand:   {self.brand}")
        print(f"Model:   {self.model}")
        print(f"Battery: {self.battery_level}%")
        print(f"Volume:  {self.volume}")
        print(f"State:   {'on' if self.is_on else 'off'}")  # wyrażenie warunkowe: on albo off


def main():
    my_phone = Phone("Samsung", "Galaxy S23", 60)  # tworzy telefon z baterią 60%

    my_phone.show_properties()         # wypisuje stan początkowy
    print()
    my_phone.call("123456789")         # telefon wyłączony, więc komunikat o błędzie
    my_phone.turn_on()                 # włącza telefon
    my_phone.call("123456789")         # teraz połączenie się udaje
    my_phone.charge(50)                # ładuje o 50%, wynik obcięty do 100
    print()
    my_phone.show_properties()         # stan po zmianach
    my_phone.turn_off()                # wyłącza telefon

if __name__ == "__main__":
    main()