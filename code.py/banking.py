def banking_system():

    accounts = {
        "Checking": 100,
        "Savings": 500,
        "Business": 1000 
    }
   
    pin = 123
    attempts = 3
    while attempts > 0:
        try:
            user_pin = int(input("What is your pin:"))
            if user_pin == pin:
                print("login successful")
                break
            else:
                attempts = attempts - 1
                print("Wrong pin. Attempts left:", attempts)
        except ValueError:
            print("PIN needs to be a number.")

    
    if attempts == 0:
        print("The account is now locked, try again in 30 minutes")
        return
    
    for account in accounts:
        print("A_N ", account)
    
    while True:
        z = input("Which account would you like to choose:" )

        if z in accounts:
            print("The account balance in " + z + " is " +  str(accounts[z]))
            balance = accounts[z]
            break
        else:
            print("Invalid account. Try again")

    while True:
        print("Welcome to the main banking system")
        print("1: Deposit")
        print("2: Withdraw")
        print("3: Check Balance")
        print("4: Exit")

        x = input("Choose an option:")
        if x not in ["1", "2", "3", "4"]:
            print("Invalid choice. Please choose 1, 2, 3, or 4.")
    
        if x == "1":
            deposit = float(input("How much money to deposit:"))
            if deposit <=  0:
                print("Amount must be positive.")
            elif deposit > 500:
                print("Cannot deposit more than 500 at a time") 
            else:
                balance = balance + deposit
                print("The deposit was successful. Your new balance is", balance)
                print("Returning to main menu")
        elif x == "2":
            withdraw = float(input("How much money would you like to withdraw:"))
            if withdraw <= 0:
                print ("Withdrawal must be positive.")
            elif withdraw > balance:
                print("Cannot proceed with transaction.")
            else:
                balance = balance - withdraw
                print("Withdrawal successful. The new balance is", balance)
                print("Returning to main menu")
        elif x == "3":
            print("Balance:",balance)
            print("Returning to main menu")
        elif x == "4":
            accounts[z] = balance
            break
        else:
            print("Invalid choice")

banking_system() 





