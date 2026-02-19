class BankAccount:
    def __init__(self,account_holder:str,balance:float):
        self.set_account_holder(account_holder)
        self.set_balance(balance)
    def display(self):
        print("Account Holder:", self.account_holder)
        print("Balance:", self.balance)

    def get_account_holder(self):
        return self.account_holder
    def set_account_holder(self,account_holder:str):
        if not isinstance(account_holder,str):
            raise ValueError("name should be string")
        self.account_holder=account_holder
    def get_balance(self):
        return self.balance

    def set_balance(self,balance:float):
        if balance < 0:
            raise ValueError("balance cannot be negative")

        self.balance=balance

    def deposit(self,amount:float):
        if amount<=0:
            raise ValueError("amount should be positive")

        self.balance=self.balance+amount
    def withdraw(self,amount:float):
        if amount <= 0:
            raise ValueError("amount must be positive")

        if amount > self.balance:
            raise ValueError("insufficient balance")

        self.balance=self.balance-amount

    def transfer(self,amount,other_account):
        self.other_account=other_account
        if amount <=0:
            raise ValueError("amount mest be positive")
        if amount >self.balance:
            raise ValueError("INSUFFICIENT FUNDS")
        if not isinstance(other_account,BankAccount):
            raise TypeError ("account should be bank account")
        self.withdraw(amount)
        other_account.deposit(amount)





