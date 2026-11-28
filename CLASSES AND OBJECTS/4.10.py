class C:
    def __init__(self, points):
        self.points = points           # lista punktów [[x, y], ...]

    def m(self, n):
        count = sum(1 for x, y in self.points if x > 0 and y > 0)  # dla każdego punktu w I ćwiartce dodaje 1
        return count >= n              # True, jeśli jest ich co najmniej n


obj = C([[2, 3], [1, 8], [-6, 4], [3, -7]])  # tworzy obiekt z 4 punktami
print(obj.m(2))                        # True, bo są 2 punkty w I ćwiartce
print(obj.m(3))                        # False, bo nie ma 3