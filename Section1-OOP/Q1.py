class BankAccount:
    __balance = 10000

    def __init__(self):
        pass

    def deposite(self,amount):
        self.amount=amount
        self.__balance +=self.amount
        print(f"Current account balance is:,{self.__balance}")


    def withdraw(self,amount):
        self.amount=amount
        if self.__balance>=self.amount:
            self.__balance -=self.amount
            print(f"Current account balance is:,{self.__balance}")

        else:
            print("Insufficient Balance")

    def get_balance(self):
        print(f"Current account balance is:,{self.__balance}")


b1=BankAccount()
b1.get_balance()
b1.deposite(10000)
b1.withdraw(5000)
b1.get_balance()


b2=BankAccount()
b2.get_balance()
b2.deposite(11000)
b2.withdraw(5500)
b2.get_balance()



