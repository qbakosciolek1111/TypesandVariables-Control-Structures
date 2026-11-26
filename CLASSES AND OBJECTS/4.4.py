from ebook import EBook


def main():
    # 1. Create a book
    book = EBook("The Hobbit", "J.R.R. Tolkien", 310)

    # 2. Open a book
    book.open()

    # 3. Display a book status
    book.display_status()

    # 4. Read a few pages
    book.read_pages(5)

    # 5. Display a book status
    book.display_status()

    # 6. Close a book
    book.close()

    # 7. Read a few pages (not possible, the book is closed)
    book.read_pages(3)

if __name__ == "__main__":
    main()