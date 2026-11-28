class Student():                       # definiuje klasę Student (szablon obiektów)
    def __init__(self):                # konstruktor, uruchamia się przy tworzeniu obiektu
        self.name = ""                 # atrybut name, na start pusty tekst
        self.age = 0                   # atrybut age, na start 0
        self.field = ""                # nowy atrybut field (kierunek), na start pusty tekst

def main():                            # funkcja z programem głównym
    student1 = Student()               # tworzy pierwszy obiekt klasy Student
    student2 = Student()               # tworzy drugi obiekt
    student3 = Student()               # tworzy trzeci obiekt

    student1.name = "Dominic"          # ustawia imię pierwszego studenta
    student1.age = 19                  # ustawia jego wiek
    student1.field = "Computer Science"  # ustawia jego kierunek

    student2.name = "Olivia"           # to samo dla drugiego studenta
    student2.age = 21
    student2.field = "Economics"

    student3.name = "Thomas"           # to samo dla trzeciego studenta
    student3.age = 20
    student3.field = "Physics"

    print('LIST OF STUDENTS')          # wypisuje nagłówek
    print('================')          # wypisuje linię pod nagłówkiem
    print(f'{student1.name}, {student1.age} years old, {student1.field}')  # f-string wstawia atrybuty do tekstu
    print(f'{student2.name}, {student2.age} years old, {student2.field}')
    print(f'{student3.name}, {student3.age} years old, {student3.field}')

if __name__ == "__main__":             # sprawdza, czy plik uruchomiono bezpośrednio
    main()                             # jeśli tak, wywołuje main()