from abc import ABC,abstractmethod

class Payment(ABC):
    def __init__(self):
        pass
    
    @abstractmethod
    def pay(self):
        print("Payment Done")
    
    @abstractmethod
    def receipt(self):
        print("Receipt Generated")

class Gpay(Payment):
    def pay(self):
        print("GPay Payment Done")

    def receipt(self):
        print("GPay receipt received")

class CreditCard(Payment):
    def pay(self):
        print("CreditCard Payment Done")

    def receipt(self):
        print("CreditCard receipt received")

g=Gpay()
g.pay()
g.receipt()

c= CreditCard()
c.pay()
c.receipt()