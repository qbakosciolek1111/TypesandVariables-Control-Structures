class SocialMediaProfile:              # klasa profilu społecznościowego
    def __init__(self, username):      # konstruktor z nazwą użytkownika
        self.username = username       # zapisuje nazwę
        self.posts = []                # pusta lista na posty

    def add_post(self, content):       # metoda dodająca post
        self.posts.append(content)     # dopisuje post na koniec listy
        print(f"{self.username} added a new post: {content}")  # komunikat o dodaniu

    def display_timeline(self):        # nowa metoda wypisująca oś czasu
        print(f"Timeline of {self.username}:")  # nagłówek z nazwą użytkownika
        for number, post in enumerate(self.posts, start=1):  # enumerate daje pary (numer, post) od 1
            print(f"{number}. {post}") # wypisuje numerowany post


def main():
    user = SocialMediaProfile("johndoe")  # tworzy użytkownika johndoe

    user.add_post("Hello, world!")     # dodaje pierwszy post
    user.add_post("Had a great day at the park!")  # drugi post
    user.add_post("What's up, Natalie? How are you?")  # trzeci post (cudzysłów "", bo jest apostrof)

    print()                            # pusta linia
    user.display_timeline()            # wypisuje oś czasu

if __name__ == "__main__":
    main()