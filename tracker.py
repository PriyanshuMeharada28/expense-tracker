import csv 
import os
from datetime import date


def add_expense():
    amount = input("enter amount spent")
    category = input("enter category(food/travel/shopping")
    today = str(date.today())

    file_exists = os.path.exists("expenses.csv")
    
    with open("expenses", "a" , newline = "") as file:
        writer = writer.csv(file)

        if not file_exists:
            writer.writerow(["Date" , "Category" , "Amount"])
        writer.writerow([today, category, amount])

    print("Expense Added!")


