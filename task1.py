sales=(12000,0,8500,15000,-200,9800)#tuple
print(sales)
print(type(sales))

sales=12000
print(sales)
print(type(sales))

sales=12000.00
print(sales)
print(type(sales))

sales='12000'
print(sales)
print(type(sales))

sales=[12000,0,8500,15000,-200,9800]
print(sales)
print(type(sales))

sales={12000,0,8500,15000,-200,9800}
print(sales)
print(type(sales))

sales={"1stmonth":12000,"2ndmonth":0,"3rdmonth":8500,"4thmonth":15000,"5thmonth":-200,"6thmonth":9800}
print(sales)
print(type(sales))

sales=[12000,0,8500,15000,-200,9800]
total=0
for x in sales:
    if x<=0:#12000<=0,0=0 skip,8500<=0,15000<=0,-200<=0 skip
        print(f"skiped invalid values {x}")
        continue
    total +=x
    print(f"add {x} to total {total} ")#12000+0=12000#0+0=skip,8500+12000=20500,20500+15000=35500,Brack35500>30000
    if total>30000:
        break
if total>=30000:
    print(f"target reached: stop at {total})")
elif total==30000:
    print(f"target reached:exact total{total}")

else:
    print(f"target not reached .Final total{total}")



class InsufficientFundsError(Exception):
    def __init__(self,balance,requested,message=None):
        self.balance=balance
        self.requested=requested
        if message is None:
             message=f"insufficient found: balance {balance} , requested {requested}"#1500 ,2000 @2nd run
        super().__init__(message)
class Account():
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.balance += amount#1000(self.balance) += 500(deposit)
        print(f"{self.owner} deposited {amount}-> balance {self.balance} ")#arun deposit 5oo -> balance 1500 @1st 
    def withdraw (self,amount):#2000
        if amount>self.balance:#2000>1500 @error
            raise InsufficientFundsError(self.balance,amount)
        self.balance-=amount#1500-2000
        print(f"{self.owner} withdraw {amount} -> balance {self.balance}")#arun withdraw 2000->balance 1500 @error
    def show(self):
        print(f"{self.owner} , {self.balance}")

A=Account("arun",1000)

try:
    A.deposit(500)
    A.withdraw(2000)
except InsufficientFundsError as e:
    print(f"Error : {e}")
finally:
    print("Transaction finished") #finally

# Inheritance and Overriding

class InsufficientFundsError(Exception):
    def __init__(self,balance,requested,message=None):
        self.balance=balance
        self.requested=requested
        if message is None:
             message=f"insufficient found: balance {balance} , requested {requested}"#1500 ,1200 @error becase mini bal 500
        super().__init__(message)
class Account():
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):#not deposit
        self.balance += amount
        print(f"{self.owner} deposited {amount}-> balance {self.balance} ")#arun deposit 5oo -> balance 1500 @1st 
    def withdraw (self,amount):#1200 #override 
        if amount>self.balance:#1200>1500 @error
            raise InsufficientFundsError(self.balance,amount)#1500,1200
        self.balance-=amount#1500-1200=300 @error ,mini 500
        print(f"{self.owner} withdraw {amount} -> balance {self.balance}")#priya withdraw 1200->balance 1500 @error 
    def show(self):
        print(f"{self.owner} , {self.balance}")
class Savingsaccount(Account):
    def __init__(self,owner,balance=0,min_balance=500):
        super().__init__(owner,balance)
        self.min_balance=min_balance
    def withdraw(self,amount):#800
        if self.balance - amount < self.min_balance:#1500-800< 700
            raise InsufficientFundsError(self.balance,amount)
        self.balance-=amount#1500-800
        print(f"{self.owner} withdraw {amount} -> balance {self.balance}")#priya withdraw 800 ->700
P=Savingsaccount("priya",1500)
for amt in (1200,800):
    try:
        P.withdraw(amt)#1200 parent used its comes error , child inhert 
    except InsufficientFundsError as e:
           print(f"Error: {e}")
print(isinstance(P, Account))

        
        

