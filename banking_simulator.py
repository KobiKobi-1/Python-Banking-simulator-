
# Python Banking Simulator
# Kobi Hutt

from decimal import Decimal, InvalidOperation

balance = Decimal("1000.00")
transactions = []
PIN = "1234"

def get_amount():
    try:
        amount = Decimal(input("Enter amount: $"))
        if amount.is_finite() and amount > 0:
            if amount == amount.quantize(Decimal("0.01")):
                return amount
    except InvalidOperation:
        pass

    print("Invalid amount.")
    return None

print("Welcome to Kobi Banking")

for attempt in range(3):
    pin = input("Enter your PIN: ")

    if pin == PIN:
        print("Login successful!")
        break

    print("Incorrect PIN.")
else:
    print("Account locked.")
    exit()

while True:
    print("\n===== BANKING MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transaction History")
    print("5. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        print(f"Balance: ${balance:.2f}")

    elif choice == "2":
        amount = get_amount()

        if amount is not None:
            balance += amount
            transactions.append(f"Deposit: +${amount:.2f}")
            print("Deposit successful!")

    elif choice == "3":
        amount = get_amount()

        if amount is not None:
            if amount <= balance:
                balance -= amount
                transactions.append(f"Withdrawal: -${amount:.2f}")
                print("Withdrawal successful!")
            else:
                print("Insufficient funds.")

    elif choice == "4":
        print("\nTransaction History")

        if not transactions:
            print("No transactions yet.")

        for transaction in transactions:
            print(transaction)

    elif choice == "5":
        print("Thank you for using Kobi Banking!")
        break

    else:
        print("Invalid option. Try again.")
