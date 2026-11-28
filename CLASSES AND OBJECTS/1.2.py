class Square:                          # klasa opisująca kwadrat
    def __init__(self, a):             # konstruktor z parametrem a (bok)
        self.a = a                     # zapisuje bok w obiekcie

    def area(self):                    # metoda licząca pole
        return self.a * self.a         # zwraca bok razy bok

    def perimeter(self):               # nowa metoda licząca obwód
        return 4 * self.a              # zwraca 4 razy bok


square1 = Square(4)                    # obiekt kwadratu o boku 4
square2 = Square(6)                    # obiekt kwadratu o boku 6

print('Square with side 4:')           # wypisuje opis
print(f'Area is {square1.area()}, Perimeter is {square1.perimeter()}')  # wywołuje obie metody i wstawia wyniki
print('Square with side 6:')
print(f'Area is {square2.area()}, Perimeter is {square2.perimeter()}')