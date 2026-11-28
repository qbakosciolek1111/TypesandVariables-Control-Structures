class EBook:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1
        self.is_open = False

    def open(self):
        self.is_open = True
        print("The book has been opened.")

    def close(self):
        self.is_open = False
        print("The book has been closed.")

    def next_page(self):
        if self.is_open and self.current_page < self.pages:
            self.current_page += 1

    def previous_page(self):
        if self.is_open and self.current_page > 1:
            self.current_page -= 1

    def read_pages(self, count):
        if not self.is_open:
            print("Cannot read, the book is closed.")
            return
        print(f"Reading {count} pages...")
        for _ in range(count):
            self.next_page()

    def display_status(self):
        print(f"Title:        {self.title}")
        print(f"Author:       {self.author}")
        print(f"Pages:        {self.pages}")
        print(f"Current page: {self.current_page}")
        print(f"State:        {'open' if self.is_open else 'closed'}")