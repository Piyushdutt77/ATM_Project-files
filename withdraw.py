from utils import data

def withdraw():
    amount=int(input("Enter amount to withdraw:"))
    if amount>0 and amount<=data["balance"]:
        data["balance"]=data["balance"]-amount
        data["transactions"].append("Withdrawn "+str(amount))
        print("Amount withdrawn")
    else:
        print("Insufficient balance or invalid amount")