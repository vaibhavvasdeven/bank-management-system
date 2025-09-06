
bank = {101: {'Name': 'Ram', "Balance": 700, "PIN": 1234}}
current_account = None   


def home_page():
    print("\n--- Home Page ---")
    print("press 1 for Existing user \npress 2 for New user")
    a = int(input("enter no: "))
    if a == 1:
        login()
    elif a == 2:
        new_user()
    else:
        print("invalid choice")
        home_page()


def calling():
    print("\npress 1 for main menu \npress 2 for home page")
    call = int(input("enter your choice: "))
    if call == 1:
        main_menu()
    else:
        home_page()


def new_user():
    import random
    account_number = random.randint(1000, 2000)
    name = input("Enter your name: ")
    pin = int(input("Enter your PIN: "))
    print("Successfully created your account with account number", account_number)
    bank[account_number] = {'Name': name, "Balance": 0, 'PIN': pin}
    home_page()   


def login():
    global current_account
    acc_no = int(input("Enter your account number: "))
    pin = int(input("Enter your PIN: "))
    if acc_no in bank and bank[acc_no]['PIN'] == pin:
        current_account = acc_no
        print("Welcome", bank[acc_no]['Name'])
        main_menu()
    else:
        print("Invalid account or PIN")
        home_page()


def main_menu():
    print("\n--- Main Menu ---")
    print("press 1 for credit amount")
    print("press 2 for debit amount")
    print("press 3 for check balance")
    print("press 4 for delete account")
    print("press 5 for home page")
    b = int(input("enter no: "))
    if b == 1:
        credit_amount()
        calling()
    elif b == 2:
        debit_amount()
        calling()
    elif b == 3:
        check_balance()
        calling()
    elif b == 4:
        delete_account()
    elif b == 5:
        home_page()
    else:
        print("invalid choice")
        main_menu()


def credit_amount():
    global current_account
    amt = float(input("enter the amount to credit: "))
    if amt > 0:
        bank[current_account]['Balance'] += amt
        print("successfully credited")
        print("updated balance:", bank[current_account]['Balance'])
    else:
        print("amount must be positive")


def debit_amount():
    global current_account
    amt = float(input("enter the amount to be debited: "))
    if amt > 0 and amt <= bank[current_account]['Balance']:
        bank[current_account]['Balance'] -= amt
        print("successfully debited")
        print("updated balance:", bank[current_account]['Balance'])
    else:
        print("insufficient funds or invalid amount")


def check_balance():
    global current_account
    print("your current balance is", bank[current_account]['Balance'])


def delete_account():
    global current_account
    confirm = input("do you want to delete your account? (yes/no): ").lower()
    if confirm == "yes":
        del bank[current_account]
        print("your account has been deleted successfully")
        current_account = None
        home_page()
    else:
        print("account deletion cancelled")
        main_menu()



home_page()


