# ebook.py
class EBook:                           # klasa e-booka
    def __init__(self, title, author, pages):  # konstruktor
        self.title = title             # tytuł
        self.author = author           # autor
        self.pages = pages             # liczba stron
        self.current_page = 1          # bieżąca strona
        self.is_open = False           # książka zamknięta

    def open(self):                    # otwiera książkę
        self.is_open = True
        print("The book has been opened.")

    def close(self):                   # zamyka książkę
        self.is_open = False
        print("The book has been closed.")

    def next_page(self):               # następna strona
        if self.is_open and self.current_page < self.pages:  # tylko gdy otwarta i nie ostatnia
            self.current_page += 1     # zwiększa numer strony o 1

    def previous_page(self):           # poprzednia strona
        if self.is_open and self.current_page > 1:  # tylko gdy otwarta i nie pierwsza
            self.current_page -= 1

    def read_pages(self, count):       # czyta kilka stron
        if not self.is_open:           # jeśli zamknięta
            print("Cannot read, the book is closed.")
            return                     # kończy metodę
        print(f"Reading {count} pages...")
        for _ in range(count):         # powtarza count razy (_ = zmienna niepotrzebna)
            self.next_page()           # przewraca stronę

    def display_status(self):          # wypisuje status
        print(f"Title:        {self.title}")
        print(f"Author:       {self.author}")
        print(f"Pages:        {self.pages}")
        print(f"Current page: {self.current_page}")
        print(f"State:        {'open' if self.is_open else 'closed'}")