from utils import data

def show_statement():
    if data["transactions"]==[]:
        print("No transactions")
    else:
        print("Transactions:")
        for t in data["transactions"]:
            print(t)