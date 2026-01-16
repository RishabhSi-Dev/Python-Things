class BankAccount:
    #creating constructor
    def __init__(self, name, acc, balance):
        self.name = name
        self.acc = acc
        self.balance = balance
    # defining my account
    def myAcc(self):
        print("YOUR DETAILS")
        print("Name: ", self.name)
        print("Account Number: ", self.acc)
        print("Balance: ", self.balance)
    # to deposit money
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
            return
        self.balance += amount
        print(f"Successfully deposited ₹{amount}")
        print(f"New Balance: ₹{self.balance}")
    # to withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdraw amount!")
            return
        if amount > self.balance:
            print("Insufficient balance!")
            return
        self.balance -= amount
        print(f"Successfully withdrawn ₹{amount}")
        print(f"New Balance: ₹{self.balance}")
    # transferring to another account
    def transfer(self, transfer_acc, amount):
        if amount <= 0:
            print("Invlaid transfer amount!")
            return
        if amount > self.balance:
            print("Insufficient balance!")
            return
        self.balance -= amount
        transfer_acc.balance += amount
        print(f"Transferred ₹{amount} to {transfer_acc.name} (Account No: {transfer_acc.acc}) successfully!")
        print(f"Your new balance: ₹{self.balance}")
# main function now
name = input("Enter your name: ")
acc = int(input("Enter your account number: "))
bal = float(input("Enter your account balance: "))
acc1 = BankAccount(name, acc, bal)
print("---------------------------------------------------------------")
print("Welcome to XYZ Bank!")
while True:
    print("\n1. Show your account details\n2. Deposit\n3. Withdraw\n4. Transfer Money")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("\n-----------------")
        acc1.myAcc()
        print("-----------------")
    elif choice == 2:
        print("\n-----------------")
        amount = float(input("Enter amount to deposit: ₹"))
        acc1.deposit(amount)
        print("-----------------")
    elif choice == 3:
        print("\n-----------------")
        amount = float(input("Enter amount to withdraw: ₹"))
        acc1.withdraw(amount)
        print("-----------------")
    elif choice == 4:
        print("\n-----------------")
        transfer = input("Enter account holder's name: ")
        account = int(input(f"Enter {transfer}'s account number: "))
        trans = float(input("Enter amount to transfer :₹"))
        acc2 = BankAccount(transfer, account, 0)
        acc1.transfer(acc2, trans)
        print("-----------------")
    elif choice == 5:
        print("\nThank You for choosing XYZ Bank!\n")
        break
    else:
        print("Invalid Choice!")
print("-------------------------------------------------------------------")