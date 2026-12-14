class Calculator:

    def add(self, a, b=0, c=0):
        print("Addition:", a + b + c)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

obj = Calculator()
obj.add(a)
obj.add(a, b)
obj.add(a, b, c)