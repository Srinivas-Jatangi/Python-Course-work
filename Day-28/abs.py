from abc import ABC, abstractmethod

class phonepe:
    def input(self):
        print("Scan QR or Enter mobile number")
    def amount(self):
        print("Enter the amount")
    def pin(self):
        print("Enter pin")

    @abstractmethod
    def transactions(self):
        pass
    def status(self):
        print("Success or Failed or Insufficient funds")

class HDFC(phonepe):
    def transactions(self):
        print("Transaction through HDFC")
    
class SBI(phonepe):
    def transactions(self):
        print("Transaction through SBI")

class AXIS(phonepe):
    def transactions(self):
        print("Transaction through AXIS")

user1=HDFC()
user1.input()
user1.amount()
user1.transactions()
user1.pin()
user1.status()

user2=SBI()
user2.input()
user2.amount()
user2.transactions()
user2.pin()
user2.status()

user3=AXIS()
user3.input()
user3.amount()
user3.transactions()
user3.pin()
user3.status()