from src.banking import BankAccount
import pytest

def test_bank_account():
    account=BankAccount("ghs",7000)
    account.deposit(9000)
    account.withdraw(5000)

    account.display()
    print("balance:",account.get_balance())

    expected=7000+9000-5000
    assert account.get_balance() == expected

def test_trasnfer():
    acc1=BankAccount("kir",9000)
    acc2=BankAccount("raj",4000)
    acc1.transfer(1500,acc2)
    print("balance of Ac1:", acc1.get_balance())
    print("balance:",acc2.get_balance())

    exe_acc1= 9000-1500
    exec_acc2=4000+1500
    assert acc1.get_balance() == exe_acc1
    assert acc2.get_balance() ==exec_acc2

