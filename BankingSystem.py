# Name: Evan Hampton
# Assignment: Final Project
#   What I liked:
# Messing around with different numbers while testing and creating the box around the transaction history was pretty fun.
#   What I struggled with:
# Even though I enjoyed the challenge it was still a very big challenge. It's hard to pinpoint what I struggled with when a lot of it felt pretty tough.
#   Explain in your own 100-150 words what you learned this semester and how each of your previous coding assignments helped to prepare you to code this project?
# I learned a lot about the basics of Python and a lot about a handful of tools and how they can combine into something very useful. The compound interest loops assignment helped with creating validation loops, the real estate analyzer helped with creating lists, and the paint job esimator helped with file output. Overall, I feel like even if it wasn't mentioned here all of them still had their own role to play in getting to where I am now.

# Keep asking until a valid positive number is entered
def PromptForInput(sPromptETH):
    bValidETH = False
    fValueETH = 0.0

    while not bValidETH:
        try:
            fValueETH = float(input(sPromptETH))
            if fValueETH > 0:
                bValidETH = True
            else:
                print("Error: the amount must be a positive number.")
        except ValueError:
            print("Error: please enter a valid number.")

    return fValueETH

# Add money to balance and record transaction
def Deposit(fBalanceETH, lHistoryETH):
    fAmountETH = PromptForInput("Enter the deposit amount: $")

    fBalanceETH = fBalanceETH + fAmountETH
    lHistoryETH.append(["Deposit", fAmountETH])

    print(f"Deposit of ${fAmountETH:,.2f} was successful.")
    return fBalanceETH


# Remove money from balance
def Withdraw(fBalanceETH, lHistoryETH):
    fAmountETH = PromptForInput("Enter the withdrawal amount: $")

    if fAmountETH > fBalanceETH:
        print(f"Error: insufficient funds. Your balance is ${fBalanceETH:,.2f}.")
    else:
        fBalanceETH = fBalanceETH - fAmountETH
        lHistoryETH.append(["Withdrawal", fAmountETH])
        print(f"Withdrawal of ${fAmountETH:,.2f} was successful.")

    return fBalanceETH


# Display the current balance
def CheckBalance(fBalanceETH):
    print(f"Your current balance is ${fBalanceETH:,.2f}")


# Print all transactions in a box
def TransactionHistory(lHistoryETH):
    print("+" + "-" * 29 + "+")
    print("| " + f"{'TRANSACTION HISTORY':<27}" + " |")
    print("+" + "-" * 29 + "+")

    if len(lHistoryETH) == 0:
        print("| " + f"{'No transactions yet.':<27}" + " |")
    else:
        for lTransactionETH in lHistoryETH:
            sTypeETH = lTransactionETH[0]
            fAmountETH = lTransactionETH[1]
            print("| " + f"{sTypeETH:<13}" + f"{fAmountETH:>14,.2f}" + " |")

    print("+" + "-" * 29 + "+")

# Apply monthly interest to balance
def InterestApplication(fBalanceETH, lHistoryETH):
    if fBalanceETH == 0:
        print("Your balance is $0.00, so no interest will be calculated.")
    else:
        fRateETH = PromptForInput("Enter the annual interest rate (%): ")

        fInterestETH = fBalanceETH * (fRateETH / 100 / 12)
        fBalanceETH = fBalanceETH + fInterestETH
        lHistoryETH.append(["Interest", fInterestETH])

        print(f"Interest applied: ${fInterestETH:,.2f}")
        print(f"New balance: ${fBalanceETH:,.2f}")

    return fBalanceETH

# Write all transactions to a text file
def ProduceStatement(lHistoryETH, fBalanceETH):
    sFileNameETH = "ETHBankStatements.txt"

    try:
        fileStatementETH = open(sFileNameETH, "w")

        fileStatementETH.write("+" + "-" * 29 + "+\n")
        fileStatementETH.write("| " + f"{'BANK STATEMENT':<27}" + " |\n")
        fileStatementETH.write("+" + "-" * 29 + "+\n")

        if len(lHistoryETH) == 0:
            fileStatementETH.write("| " + f"{'No transactions.':<27}" + " |\n")
        else:
            for lTransactionETH in lHistoryETH:
                sTypeETH = lTransactionETH[0]
                fAmountETH = lTransactionETH[1]
                fileStatementETH.write("| " + f"{sTypeETH:<13}" + f"{fAmountETH:>14,.2f}" + " |\n")

        fileStatementETH.write("+" + "-" * 29 + "+\n")
        fileStatementETH.write("| " + f"{'Ending Balance':<13}" + f"{fBalanceETH:>14,.2f}" + " |\n")
        fileStatementETH.write("+" + "-" * 29 + "+\n")

        fileStatementETH.close()
        print(f"Statement saved to {sFileNameETH}")
    except IOError:
        print("Error: the statement file could not be written.")

# Main Menu control
def main():
    fBalanceETH = 0.0
    lHistoryETH = []
    iOptionETH = 0

    print("Welcome to Evan's Python Mini Banking System")

    while iOptionETH != 6:
        print()
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Apply Interest Calculation")
        print("6. Exit")

        try:
            iOptionETH = int(input("Choose an option (1-6): "))
        except ValueError:
            iOptionETH = 0

        print()

        if iOptionETH == 1:
            fBalanceETH = Deposit(fBalanceETH, lHistoryETH)
        elif iOptionETH == 2:
            fBalanceETH = Withdraw(fBalanceETH, lHistoryETH)
        elif iOptionETH == 3:
            CheckBalance(fBalanceETH)
        elif iOptionETH == 4:
            TransactionHistory(lHistoryETH)
        elif iOptionETH == 5:
            fBalanceETH = InterestApplication(fBalanceETH, lHistoryETH)
        elif iOptionETH == 6:
            ProduceStatement(lHistoryETH, fBalanceETH)
            print("Thank you for banking with us. Goodbye!")
        else:
            print("Invalid option. Please enter a number from 1 to 6.")

main()