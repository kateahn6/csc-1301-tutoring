# Assignment 1
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def display_info(self):
        print(f"This car is a {self.year} {self.brand}")

car1 = Car("Toyota", 2020)
car1.display_info()

# Assignment 2
class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Not enough funds")

    def display_balance(self):
        print(f"Balance: {self.balance}")
        print(f"Withdraw: {self.balance}")
        print(f"Deposit: {self.balance}")



acc = BankAccount("John")
acc.deposit(100)
acc.withdraw(40)
acc.display_balance()

# Assignment 3
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        return sum(self.grades) / len(self.grades)

    def is_passing(self):
        return self.average() >= 60

s1 = Student("Alice")
s2 = Student("Bob")

s1.add_grade(80)
s1.add_grade(70)

s2.add_grade(50)
s2.add_grade(40)

for s in [s1, s2]:
    print(s.name)
    print("Average:", s.average())
    print("Passing:", s.is_passing())