balance = 1000


def check_balance():
    """checks the current balance and print it"""
    print(f"balance: {balance}")



def deposit():
    """Validate the deposit & returns the New balance after adding the deposit amount"""
    global balance
    deposit_amount = float(input("Enter deposit amount:"))
    if deposit_amount > 0:
        balance += deposit_amount
        print(f"✅Deposited: {deposit_amount}, New balance: {balance}")
    else:
        print("❌Invalid amount")



def withdraw():
    """Checks left amount after withdrawl"""
    global balance
    withdraw_amount = int(input("Enter withdrawal amount:"))
    if withdraw_amount > 0 and withdraw_amount <= balance:
        balance -= withdraw_amount
        print(f'🪙Left balance: {balance}')
    elif withdraw_amount <= 0:
        print('❌Invalid amount')
    else:
        print('👎Insufficient amount')



while True:
    print("\n---ATM Menu---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose an option👆:")

    if choice == "1":
        check_balance()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        print("Thank You 🙏")
        break
    else:
        print("❌Invalid Option")
