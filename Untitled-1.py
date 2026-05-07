# class calculator():
#     def __init__(self,addition,subtraction,multiplcation):
#         self.addition = addition
#         self.multiplication = multiplcation
#         self.substraction = subtraction
#     def take_input(self):
#         self.addition = map(int(input("Enter the value of a,b"))).spilt()
#         self.multiplication = map(int(input("Enter the value of a,b"))).spilt()  
#         self.substraction = map(int(input("Enter the value of "))).spilt()  
#     def function_performed(self,a,b):
#         addition = a+b
#         return (addition)
#         print("Addition",addition)
#         self.substraction = a-b
#         return(substraction)
#         print("substraction",substraction)
#         self.multiplication = a*b
#         return(self.multiplication)
#         print("multiplication",multiplication)
class Calculator:
    def __init__(self):
        self.a = 0
        self.b = 0

    def take_input(self):
        self.a, self.b = map(int, input("Enter two values (a b): ").split())

    def addition(self):
        return self.a + self.b

    def subtraction(self):
        return self.a - self.b

    def multiplication(self):
        return self.a * self.b


# 🔹 Using the class
calc = Calculator()
calc.take_input()

print("Addition:", calc.addition())
print("Subtraction:", calc.subtraction())
print("Multiplication:", calc.multiplication()) 


