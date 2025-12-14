class Account:

    def __init__(self, acc_no, owner, balance=0):
        self.acc_no=acc_no
        self.owner=owner
        self.balance=balance
    
    def deposit(self, amount):
        if amount>0:
            self.balance+=amount
            print(f"Deposited ₹{amount}. New Balance: ₹{self.balance}")
        else:
            print("Deposited amount will pe positive")
            
    def withdrwal(self, amount):
        if amount>0:
            self.balance=self.balance-amount
            print(f"withdrwal ₹{amount}. New Balance: ₹{self.balance}")
        else:
            print("Withdrwal amount will pe positive")

my_acc=Account("0112", "sameer")
ruma_acc=Account("252550", "RUMA", 25000)

print(my_acc.balance)
print(ruma_acc.balance)

my_acc.deposit(40000)
ruma_acc.withdrwal(5000)