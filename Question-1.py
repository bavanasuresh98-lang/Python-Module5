# Constructors in Python - Welcome Message with Student Name
class Student:
    def __init__(self):
        self.a = input("Enter student name: ")

    def show(self):
        print("This is non-parameterized constructor")
        print(f"Welcome, {self.a}!")


s = Student()
s.show()
