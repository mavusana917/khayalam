
class ATM:
    def __init__(self):
        self.balance = 1000
        self.pin = "1234"
        self.attempts = 0

    def authenticate(self):
        while self.attempts < 3:
            pin = input("Enter your PIN: ")
            if pin == self.pin:
                print("Login successful!")
                return True
            else:
                self.attempts += 1
                print(f"Incorrect PIN. You have {3 - self.attempts} attempts left.")
        print("Maximum attempts reached. Account locked.")
        return False

    def menu(self):
        while True:
            print("\nATM Menu:")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                self.check_balance()
            elif choice == "2":
                self.deposit()
            elif choice == "3":
                self.withdraw()
            elif choice == "4":
                print("Thank you for using our ATM!")
                break
            else:
                print("Invalid choice. Please try again.")

    def check_balance(self):
        print(f"Your current balance is: ${self.balance}")

    def deposit(self):
        try:
            amount = float(input("Enter the amount to deposit: $"))
            if amount <= 0:
                print("Invalid amount.")
            else:
                self.balance += amount
                print(f"Deposited ${amount}. Your new balance is: ${self.balance}")
        except ValueError:
            print("Invalid input. Please enter a number.")

    def withdraw(self):
        try:
            amount = float(input("Enter the amount to withdraw: $"))
            if amount > self.balance:
                print("Insufficient funds.")
            elif amount <= 0:
                print("Invalid amount.")
            else:
                self.balance -= amount
                print(f"Withdrew ${amount}. Your new balance is: ${self.balance}")
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    atm = ATM()
    if atm.authenticate():
        atm.menu()

if __name__ == "__main__":
    main()

