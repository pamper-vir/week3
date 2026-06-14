class BankAccount:
    def __init__(self,balance):
        self.balance=balance
    def deposit(self,money):
        self.balance+=money
        print("存款成功！")
    def withdraw(self,money):
        if(self.balance<money):
            print("取款失败，余额不足！")
        else:
            self.balance-=money
            print("取款成功！")
    def print(self):
        print("你的余额为",self.balance)
print("如存款,请输入1")
print("如取款,请输入2")
print("如退出账户,请输入3")
balance=0
account=BankAccount(balance)
account.print()
while True:
    type=int(input("请输入一个数字:"))
    if type==1:
        money=float(input("请输入你要存入的金额:"))
        account.deposit(money)
        account.print()
    elif type==2:
        money=float(input("请输入你要取出的金额:"))
        account.withdraw(money)
        account.print()
    else:
        print("成功退出账户")
        break

