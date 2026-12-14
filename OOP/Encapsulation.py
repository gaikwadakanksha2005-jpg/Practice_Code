class Bank:

    def __init__(self,balance):
        self.__balance = balance

    def show_balance(self):
        print("Balance:", self.__balance)
n=int(input("Enter number:"))
b1 = Bank(n)

b1.show_balance()