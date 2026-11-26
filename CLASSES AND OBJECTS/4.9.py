class C:
    def __init__(self, name, surname, age, seniority):
        self.name = name
        self.surname = surname
        self.age = age
        self.seniority = seniority

    def __str__(self):
        text = self.surname + self.name[0]
        if self.age >= 18:
            text = text.upper()
        else:
            text = text.lower()
        return text + str(self.seniority)


print(C("Anna", "May", 17, 7))
print(C("George", "Brown", 21, 4))