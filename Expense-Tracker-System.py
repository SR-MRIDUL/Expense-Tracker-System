#Expense tracker
#-add expense
#-view exp.
#-show
#exp into csv
#-load exp when program starts

import csv
from datetime import datetime

file= "expenses.csv"

def load_expenses():
    expenses=[]
    try:
        with open(file,"r") as f:
            reader =csv.reader(f)
            next(reader)
            for row in reader:
                category,amount,date=row
                expenses.append({
                    "Category":category,
                    "Amount":float(amount),
                    "Date":date
                })
    except FileNotFoundError:
        pass
    return expenses


def save_expenses(expenses):
    with open(file, "w" ,newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["Category","Amount","Date"])
        for exp in expenses:
            writer.writerow([exp["Category"],exp["Amount"],exp["Date"]])
            

def add_expenses(expenses):
    category= input("Enter Category(Food,shopping): ")
    amount=float(input("Enter Amount: "))
    date=datetime.now().strftime("%Y-%m-%d")
    
    expenses.append({
        
        "Category":category,
        "Amount":float(amount),
        "Date":date
        })
    print("Expense Added Succesfully")
    
    
def view_expenses(expenses):
    if not expenses:
        print("No Expenses File.")
    
    print("------All Expenses------")
    for e in expenses:
        print(f"{e['Date']} {e['Category']} : {e['Amount']} TK")
    
    print("-------------------------")
    
def show_expenses(expenses):
    total= sum(e["Amount"] for e in expenses)
    print(f"Total Spent: {total} TK")
    

def main():
    expenses=load_expenses()
    
    while True:
        print("\n=======Expense Tracker========")
        print("1.Add expense.")
        print("2.View expense.")
        print("3.Total Spent.")
        print("4.Exit.")
        
        choice= input("Enter Your Choice(1-4): ")
        
        if choice =="1":
            add_expenses(expenses)
            save_expenses(expenses)
        elif choice =="2":
            view_expenses(expenses)
        elif choice =="3":
            show_expenses(expenses)
        elif choice =="4":
            save_expenses(expenses)
            print("Bye")
            break
        else:
            print("Invalid optoin.")
            
main()
            
        