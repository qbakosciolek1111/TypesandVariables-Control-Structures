class Book():                          # klasa książki
    def __init__(self, title, author, pages, price):  # konstruktor, price to nowy parametr
        self.title = title             # tytuł
        self.author = author           # autor
        self.pages = pages             # liczba stron
        self.price = price             # cena
        self.current_page = 1          # bieżąca strona, na start 1
        self.is_open = False           # książka na start zamknięta

    def open(self):                    # otwiera książkę
        self.is_open = True

    def close(self):                   # zamyka książkę
        self.is_open = False

    def change_page(self, page):       # zmienia stronę
        self.current_page = page       # zapisuje nowy numer strony

    def display_info(self):            # wypisuje informacje o książce
        print(f"My favourite book is {self.title}.")  # tytuł
        print(f"Written by {self.author}.")           # autor
        print(f"This book has {self.pages} pages.")   # liczba stron
        print(f"The price of the book is {self.price}.")  # dodana linia z ceną
        if self.is_open:               # jeśli książka jest otwarta
            print(f"I am just reading the book, page {self.current_page}.")
        else:                          # w przeciwnym razie
            print("I am going to read the book later.")


def main():
    favourite_book = Book(             # tworzy obiekt książki
        "Harry Potter and the Philosopher's Stone",  # tytuł
        "J. K. Rowling", 223, 48)      # autor, strony, cena (48)

    favourite_book.open()              # otwiera książkę
    favourite_book.change_page(15)     # ustawia stronę 15
    favourite_book.display_info()      # wypisuje dane
    favourite_book.close()             # zamyka książkę

if __name__ == "__main__":
    main()