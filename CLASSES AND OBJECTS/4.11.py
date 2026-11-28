class C:
    def __init__(self, sectors):
        self.sectors = sectors         # słownik: sektor -> liczba kibiców

    def m1(self, s, n):
        self.sectors[s] = n            # zmienia liczbę kibiców w sektorze lub dodaje nowy sektor

    def m2(self, s):
        return sum(self.sectors.get(sector, 0) for sector in s)  # po każdej literze s sumuje kibiców; .get() daje 0, gdy sektora brak


obj = C({"A": 120, "D": 150, "G": 90, "K": 110})  # tworzy stadion
obj.m1("G", 130)                       # G zmienia się z 90 na 130
print(obj.m2("GD"))                    # 130 + 150 = 280
print(obj.m2("KEJ"))                   # K = 110, E i J nie istnieją (0), razem 110