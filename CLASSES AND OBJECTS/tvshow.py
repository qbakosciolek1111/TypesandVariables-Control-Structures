from tv import TV                      # importuje klasę TV z pliku tv.py (ten sam folder)


def main():                            # funkcja z programem głównym
    tv = TV()                          # tworzy obiekt telewizora
    tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN",
                     "Filmbox", "Discovery", "HBO"])  # programuje 7 kanałów (lista może być w kilku liniach)
    tv.turn_on()                       # włącza telewizor

    tv.show_status()                   # kanał 1: "TV is on, channel 1 (TVP1), volume 0"
    tv.set_channel(4)                  # przełącza na kanał 4
    tv.show_status()                   # pokazuje (TVN)
    tv.set_channel(7)                  # przełącza na kanał 7
    tv.show_status()                   # pokazuje (HBO)
    tv.set_channel(9)                  # kanał spoza listy
    tv.show_status()                   # numer bez nazwy
    tv.set_channel(2)                  # wraca na kanał 2
    tv.show_status()                   # pokazuje (TVP2)

    for _ in range(3):                 # powtarza 3 razy; _ oznacza zmienną, której nie używamy
        tv.volume_up()                 # głośność rośnie do 3
    tv.show_status()                   # volume 3

    tv.volume_down()                   # ścisza o 1 (2)
    tv.show_status()                   # volume 2

    for _ in range(5):                 # 5 razy ścisza, ale głośność zatrzyma się na 0
        tv.volume_down()
    tv.show_status()                   # volume 0

    for _ in range(12):                # 12 razy podgłaśnia, ale głośność zatrzyma się na 10
        tv.volume_up()
    tv.show_status()                   # volume 10

    tv.turn_off()                      # wyłącza telewizor
    tv.show_status()                   # "TV is off"

if __name__ == "__main__":             # sprawdza, czy plik uruchomiono bezpośrednio
    main()                             # jeśli tak, uruchamia main()