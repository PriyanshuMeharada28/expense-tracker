import csv 
import os
from datetime import date


def add_expense():
    amount = input("enter amount spent")
    category = input("enter category(food/travel/shopping")
    today = str(date.today())

    file_exists = os.path.exists("expenses.csv")
    
    with open("expenses.csv", "a" , newline = "") as file:
        writer = writer.csv(file)

        if not file_exists:
            writer.writerow(["Date" , "Category" , "Amount"])
        writer.writerow([today, category, amount])

    print("Expense Added!")


def view_summary():
    if not os.path.exists("expenses.csv"):
        print("No expenses found yet")
        return
    
    totals = {}

    with open("expenses.csv" , "r") as file:
        reader = csv.DictReader(file)

        for row in reader :
            category = row[reader]
            amount = float(row[reader])
            if category in totals :
                totals[category] += amount

            else :
                totals[category] = amount
            
        print("\n--- Expense summary ---")

        for category,total in totals.items():
            print(f"{category}: {total}")

def main():
    while True:
        print("\nExpense tracker")
        print("1. Add expense")
        print("2. View summary")
        print("3. Exit")

        choice = input("Choose an option:") 

        if choice == "1" :
            add_expense()
        elif choice == "2":
            view_summary()
        elif choice =="3":
            print("goodbye")
            break
        else:
            print("Invalid Option, Try again")



