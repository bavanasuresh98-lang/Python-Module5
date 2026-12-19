# Arithmetic Operations Using Multiple Inheritance in Python
class Calculation1:
    def Summation(self, a, b):
        return a + b


class Calculation2:
    def Subtraction(self, a, b):
        return a - b


class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

calc = Derived()
print("Addition:", calc.Summation(a, b))
print("Subtraction:", calc.Subtraction(a, b))
print("Division:", calc.Division(a, b))
