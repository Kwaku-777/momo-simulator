correct_pin = "1234"
balance = 0.0
max_withdrawal = 1000
transactions = []

attempts = 3
while attempts > 0:
    entered_pin = input("Enter PIN: ")
    if entered_pin == correct_pin:
        print("PIN correct.")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"Incorrect PIN. {attempts} attempts remaining.")
        else:
            print("Too many incorrect attempts. Your account is locked for a month.")
            exit()

while True:
    print("Menu:")
    print("C - Check balance")
    print("D - Deposit money")
    print("W - Withdraw money")
    print("T - Transfer money")
    print("H - Transaction history")
    print("P - Change PIN")
    print("E - Exit")
    
    option = input("Enter option: ").upper()
    
    if option == "C":
        print(f"Your balance is ${balance:.2f}")
        
        
    elif option == "D":
        while True:
            amount_str = input("Enter amount to deposit: $")
            try:
                amount = float(amount_str)
                if amount <= 0:
                    print("Amount must be positive. Please try again.")
                    continue
                balance += amount
                print(f"Deposit successful. New balance: ${balance:.2f}")
                transactions.append(("Deposit", amount, balance))
                break
            except ValueError:
                print("Invalid amount. Please enter a numeric value.")
    
    elif option == "W":
        while True:
            amount_str = input("Enter amount to withdraw: $")
            try:
                amount = float(amount_str)
                if amount <= 0:
                    print("Amount must be positive. Please try again.")
                    continue
                if amount > max_withdrawal:
                    print(f"Withdrawal amount exceeds maximum limit of ${max_withdrawal:.2f}")
                    continue
                if amount > balance:
                    print(f"Insufficient funds. Your current balance is ${balance:.2f}")
                    break
                balance -= amount
                print(f"Withdrawal successful. New balance: ${balance:.2f}")
                transactions.append(("Withdrawal", -amount, balance))
                break
            except ValueError:
                print("Invalid amount. Please enter a numeric value.")
    
    elif option == "T":
        while True:
            amount_str = input("Enter amount to transfer: $")
            try:
                amount = float(amount_str)
                if amount <= 0:
                    print("Amount must be positive. Please try again.")
                    continue
                if amount > balance:
                    print(f"Insufficient funds. Your current balance is ${balance:.2f}")
                    break
                
                reciever = input("Enter recipient account number: ")
                if not reciever.isdigit() or len(reciever) < 10:
                    print("Invalid account number. Please try again.")
                    continue
                
                balance -= amount
                print(f"Transfer of ${amount:.2f} to account {reciever} successful.")
                print(f"New balance: ${balance:.2f}")
                transactions.append(("Transfer", -amount, balance))
                break
            except ValueError:
                print("Invalid amount. Please enter a numeric value.")
    
    elif option == "H":
        print(" Last 5 Transactions ")
        if not transactions:
            print("No transactions yet.")
        else:
            for trans in transactions[-5:]:
                type_, amount, balance_at_time = trans
                if type_ == "Balance Check":
                    print(f"{type_}: Balance was ${balance_at_time:.2f}")
                else:
                    extra = "added to" if amount > 0 else "deducted from"
                    print(f"{type_}: ${abs(amount):.2f} {extra} account. New balance: ${balance_at_time:.2f}")
    
    elif option == "P":
        while True:
            new_pin = input("Enter new 4-digit PIN: ")
            if len(new_pin) == 4 and new_pin.isdigit():
                confirm_pin = input("Confirm new 4-digit PIN: ")
                if new_pin == confirm_pin:
                    correct_pin = new_pin
                    print("PIN changed successfully! Please enter your new PIN to continue.")
                    attempts = 3
                    while attempts > 0:
                        entered_pin = input("Enter new PIN to verify: ")
                        if entered_pin == correct_pin:
                            print("PIN verified successfully.")
                            break
                        else:
                            attempts -= 1
                            if attempts > 0:
                                print(f"Incorrect PIN. {attempts} attempts remaining.")
                            else:
                                print("Too many incorrect attempts. Your account is locked for a month.")
                                exit()
                    break
                else:
                    print("PINs do not match. Please try again.")
            else:
                print("PIN must be exactly 4 digits. Please try again.")

    
    elif option == "E":
        print("Exiting program. Goodbye!")
        break
    
    else:
        print("Invalid option. Please try again.")