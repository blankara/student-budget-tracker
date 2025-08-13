# Student Budget Tracker
import matplotlib.pyplot as plt
from colorama import Fore, Style

def welcome():
    print(Fore.CYAN + "📊 Welcome to the Student Budget Tracker!" + Style.RESET_ALL)
    name = input("Enter your name: ")
    print(f"Hello, {name}! Let's manage your budget.\n")
    return name

def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print(Fore.RED + "Please enter a positive number." + Style.RESET_ALL)
            else:
                return value
        except ValueError:
            print(Fore.RED + "Invalid input. Please enter a number." + Style.RESET_ALL)

def get_income():
    return get_positive_float("Enter your monthly income (PLN): ")

def get_expenses():
    categories = ["Food", "Transport", "Entertainment", "Other"]
    expenses = {}
    for category in categories:
        amount = get_positive_float(f"Enter your {category} expenses (PLN): ")
        expenses[category] = amount
    return expenses

def calculate_balance(income, expenses):
    total_expenses = sum(expenses.values())
    balance = income - total_expenses
    return total_expenses, balance

def show_summary(expenses, total_expenses, balance):
    print("\n📋 Budget Summary:")
    for category, amount in expenses.items():
        print(f"{category}: {amount} PLN")
    print(f"\nTotal Expenses: {total_expenses} PLN")
    print(f"Remaining Balance: {balance} PLN")
    if balance < 0:
        print(Fore.RED + "⚠️ You're over budget!" + Style.RESET_ALL)
    else:
        print(Fore.GREEN + "✅ You're within budget!" + Style.RESET_ALL)

def show_chart(expenses):
    categories = list(expenses.keys())
    amounts = list(expenses.values())
    plt.pie(amounts, labels=categories, autopct='%1.1f%%')
    plt.title("Expense Breakdown")
    plt.show()

def save_to_file(name, income, expenses, balance):
    with open(f"{name}_budget_summary.txt", "w") as file:
        file.write(f"Name: {name}\nIncome: {income} PLN\n")
        for category, amount in expenses.items():
            file.write(f"{category}: {amount} PLN\n")
        file.write(f"Remaining Balance: {balance} PLN\n")

# 🟢 Run the App
name = welcome()
income = get_income()
expenses = get_expenses()
total_expenses, balance = calculate_balance(income, expenses)
show_summary(expenses, total_expenses, balance)
show_chart(expenses)
save_to_file(name, income, expenses, balance)
