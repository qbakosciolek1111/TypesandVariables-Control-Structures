class Song:                            # klasa utworu muzycznego
    def __init__(self, performer, title, album, year):  # konstruktor
        self.performer = performer     # wykonawca
        self.title = title             # tytuł
        self.album = album             # album
        self.year = year               # rok

    def __str__(self):                 # specjalna metoda, wywoływana przez print(obiekt)
        return (f"Performer: {self.performer}\n"  # zwraca napis; \n = nowa linia
                f"Title:     {self.title}\n"      # spacje wyrównują kolumnę
                f"Album:     {self.album}\n"
                f"Year:      {self.year}")


song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)  # pierwszy obiekt
song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)     # drugi obiekt

print(song1)                           # Python sam wywołuje song1.__str__()
print()                                # pusta linia
print(song2)