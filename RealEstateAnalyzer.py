# Name: Evan Hampton
# Assignment: Real Estate Analyzer
#   What I liked:
# Creating the list itself, messing with random numbers and seeing it come together when it was done was fun.
#   What I struggled with:
# Creating all of the functions for the list was a challenge.
#   Explain in your own words what a list is and how it works:
# A list is a data structure used to store a collection of items. The list is ordered and changeable.
#   Give an example of how a list could be used in one of your previous projects:
# It could've been used in the grade analyzer so that it could've ordered the grades from lowest to highest.

# Constant for the commission rate
COMMISSION_RATE = .03

# Asks until positive number is entered
def getFloatInput(sPromptETH):
    while True:
        try:
            fValueETH = float(input(sPromptETH))
            if fValueETH > 0:
                return fValueETH
            else:
                print('Error: the value must be positive and not zero.')
        except ValueError:
            print('Error: please enter a valid number.')

# Return median as a float
def getMedian(lValuesETH):
    iCountETH = len(lValuesETH)
    iMiddleETH = iCountETH // 2

    if iCountETH % 2 == 1:
        fMedianETH = lValuesETH[iMiddleETH]
    else:
        fMedianETH = (lValuesETH[iMiddleETH] + lValuesETH[iMiddleETH - 1]) / 2

    return fMedianETH

def getSortedList(lValuesETH):
    lWorkingETH = []
    for fValueETH in lValuesETH:
        lWorkingETH.append(fValueETH)

    lSortedETH = []
    while len(lWorkingETH) > 0:
        fSmallestETH = min(lWorkingETH)
        lSortedETH.append(fSmallestETH)
        lWorkingETH.remove(fSmallestETH)

    return lSortedETH

def main():
    # List to store all values
    lSalesETH = []

    # Repeat until the user enters N
    sAnotherETH = 'Y'
    while sAnotherETH == 'Y':
        fSalesPriceETH = getFloatInput('Enter property sales value: ')
        lSalesETH.append(fSalesPriceETH)

        # Keep asking until a Y or N is entered
        sAnotherETH = input('Enter another value Y or N: ').upper()
        while sAnotherETH != 'Y' and sAnotherETH != 'N':
            sAnotherETH = input('Enter another value Y or N: ').upper()

    # Sort the list from smallest to largest
    lSortedETH = getSortedList(lSalesETH)

    # Output each entry in the sorted list
    print()
    print('Sorted sales values:')
    for fSaleETH in lSortedETH:
        print('$', format(fSaleETH, ',.2f'), sep='')

    # Minimum
    fMinimumETH = min(lSortedETH)

    # Maximum
    fMaximumETH = lSortedETH[len(lSortedETH) - 1]

    # Total
    fTotalETH = 0.0
    for fSaleETH in lSortedETH:
        fTotalETH += fSaleETH

    # Average
    fAverageETH = fTotalETH / len(lSortedETH)

    # Median
    fMedianETH = getMedian(lSortedETH)

    # Commission
    fCommissionETH = fTotalETH * COMMISSION_RATE

    print()
    print('Minimum:    $', format(fMinimumETH, ',.2f'), sep='')
    print('Maximum:    $', format(fMaximumETH, ',.2f'), sep='')
    print('Total:      $', format(fTotalETH, ',.2f'), sep='')
    print('Average:    $', format(fAverageETH, ',.2f'), sep='')
    print('Median:     $', format(fMedianETH, ',.2f'), sep='')
    print('Commission: $', format(fCommissionETH, ',.2f'), sep='')

main()