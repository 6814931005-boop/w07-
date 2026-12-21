
class Staff:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def yearIncome(self):
        return self.salary * 12
