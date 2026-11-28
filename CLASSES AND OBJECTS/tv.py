class TV:                              # klasa opisująca telewizor
    def __init__(self):                # konstruktor, uruchamia się przy tworzeniu obiektu
        self.is_on = False             # telewizor na start wyłączony
        self.channel_no = 1            # na start kanał numer 1
        self.channels = []             # lista nazw kanałów, na start pusta (telewizor nieprogramowany)
        self.volume = 0                # głośność na start 0

    def turn_off(self):                # wyłącza telewizor
        self.is_on = False             # zmienia stan na wyłączony

    def turn_on(self):                 # włącza telewizor
        self.is_on = True              # zmienia stan na włączony

    def set_channel(self, new_channel_no):  # ustawia numer kanału
        self.channel_no = new_channel_no    # zapisuje nowy numer w obiekcie

    def set_channels(self, channels_list):  # programuje kanały
        self.channels = channels_list       # podmienia listę kanałów na przekazaną

    def show_channels(self):           # wypisuje listę kanałów
        if len(self.channels) == 0:    # len() zwraca liczbę elementów; 0 = brak kanałów
            print("No channels available")
        else:
            print("Channel list:")
            for number, name in enumerate(self.channels, start=1):  # enumerate daje pary (numer, nazwa), numeracja od 1
                print(f"{number}. {name}")  # np. "4. TVN"

    def volume_up(self):               # zwiększa głośność
        if self.volume < 10:           # tylko jeśli nie osiągnięto maksimum
            self.volume += 1           # zwiększa o 1

    def volume_down(self):             # zmniejsza głośność
        if self.volume > 0:            # tylko jeśli nie osiągnięto minimum
            self.volume -= 1           # zmniejsza o 1

    def show_status(self):             # wypisuje status telewizora
        if self.is_on:                 # status szczegółowy tylko przy włączonym
            status = f"TV is on, channel {self.channel_no}"  # zaczyna budować tekst
            if 1 <= self.channel_no <= len(self.channels):   # czy numer kanału jest na liście (łączone porównanie)
                status += f" ({self.channels[self.channel_no - 1]})"  # dokleja nazwę; -1, bo kanały od 1, a indeksy listy od 0
            status += f", volume {self.volume}"  # dokleja głośność
            print(status)              # wypisuje gotowy tekst
        else:
            print("TV is off")         # przy wyłączonym tylko ten komunikat