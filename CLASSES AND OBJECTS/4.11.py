class C:
    def __init__(self, sectors):
        self.sectors = sectors

    def m1(self, s, n):
        self.sectors[s] = n

    def m2(self, s):
        return sum(self.sectors.get(sector, 0) for sector in s)


obj = C({"A": 120, "D": 150, "G": 90, "K": 110})
obj.m1("G", 130)
print(obj.m2("GD"))   # 280
print(obj.m2("KEJ"))  # 110