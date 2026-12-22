# Name: Evan Hampton
# Assignment: Compound Interest Loops
#   What I liked about this assignment:
# I always enjoy the assignments where it involves math equations 
#   What I struggled with:
# Figuring out how many months were needed to reach the goal was a struggle.
#   Explain the common and difference of Python while and for loops. Both repeat code. 
# A for loop repeats a set number of times, and range handles the counting for it.
# A while loop is better for if you don't know the number of iterations in advance, but a for loop is better for a fixed number of iterations that you know in advance.
#   Which type of loops did you use for this assignment and why?
# I mostly used while loops for the input validation.
#   How many loops are present in your code?
# There's 6 in total. 4 are while loops, 1 is a for loop, and 1 is a while goal loop.
#   Share 3 things you learned on this assignment:
# 1. How to use a range with a start and stop more efficiently.
# 2. A better understanding of the difference between for and while loops.
# 3. a better understanding of how to use +=.

# Get and validate the inputs
fDepositETH = 0
while fDepositETH <= 0:
    try:
        fDepositETH = float(input('Enter the deposit amount: '))
        if fDepositETH <= 0:
            print('Error: the deposit must be greater than zero.')
    except ValueError:
        print('Error: the deposit must be a number.')

fRateETH = 0
while fRateETH <= 0:
    try:
        fRateETH = float(input('Enter the yearly interest rate percentage: '))
        if fRateETH <= 0:
            print('Error: the interest rate must be greater than zero.')
    except ValueError:
        print('Error: the interest rate must be a number.')

iMonthsETH = 0
while iMonthsETH <= 0:
    try:
        iMonthsETH = int(input('Enter the number of months: '))
        if iMonthsETH <= 0:
            print('Error: the number of months must be greater than zero.')
    except ValueError:
        print('Error: the number of months must be a whole number.')

fGoalETH = -1
while fGoalETH < 0:
    try:
        fGoalETH = float(input('Enter your savings goal (0 or more): '))
        if fGoalETH < 0:
            print('Error: the goal cannot be negative.')
    except ValueError:
        print('Error: the goal must be a number.')

# Percentage / decimal / monthly rate
fMonthlyRateETH = fRateETH / 100 / 12

# Show the balance for each month
fBalanceETH = fDepositETH
print()
for iMonthETH in range(1, iMonthsETH + 1):
    fBalanceETH += fBalanceETH * fMonthlyRateETH
    print(f'Month {iMonthETH:>4}   Balance: ${fBalanceETH:>15,.2f}')

# Find how many months it takes to reach the goal
fBalanceETH = fDepositETH
iMonthsToGoalETH = 0
while fBalanceETH < fGoalETH:
    fBalanceETH += fBalanceETH * fMonthlyRateETH
    iMonthsToGoalETH += 1

print()
print(f'It will take {iMonthsToGoalETH:,.0f} months to reach your goal of ${fGoalETH:,.2f}.')