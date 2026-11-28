class C:
    def __init__(self, name, surname, age, seniority):  # dane w kolejności z zadania
        self.name = name               # imię
        self.surname = surname         # nazwisko
        self.age = age                 # wiek
        self.seniority = seniority     # staż w latach

    def __str__(self):                 # tekstowa reprezentacja obiektu
        text = self.surname + self.name[0]  # nazwisko + pierwsza litera imienia (name[0])
        if self.age >= 18:             # dorosły
            text = text.upper()        # wielkie litery
        else:                          # niepełnoletni
            text = text.lower()        # małe litery
        return text + str(self.seniority)  # str() zamienia staż na tekst i dokleja na końcu


print(C("Anna", "May", 17, 7))         
print(C("George", "Brown", 21, 4))     