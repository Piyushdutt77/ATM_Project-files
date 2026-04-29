from utils import data

def deposit():
    amount=int(input("Enter amount to deposit:"))
    if amount>0:
        data["balance"]=data["balance"]+amount
        data["transactions"].append("Deposited "+str(amount))
        print("Amount deposited")
    else:
        print("Invalid amount")