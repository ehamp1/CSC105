# Name: Evan Hampton
# Assignment: Paint Job Estimator
#   What I liked about this assignment:
# I enjoyed messing around with different random numbers for fun while experimenting.
#   What I struggled with:
# Creating all of the individual functions to gather the total cost was a challenge, and getting it to create a .txt file was an interesting challenge.
#   What a function is and how to code and use one:
# A function is a block that does a specific task, and you use it by creating what the function does and then calling on it when you wanna use it.
#   Two reasons why you should code functions:
# 1. They are great for organization and help you avoid repeating code.
# 2. They are helpful for implementing new changes to your code easier.

def getFloatInput(strPromptETH):
    while True:
        try:
            fValueETH = float(input(strPromptETH))
            if fValueETH <= 0:
                print("Error: the value must be positive and non-zero. Try again.")
                continue
            return fValueETH
        except ValueError:
            print("Error: please enter a valid number. Try again.")


def getGallonsOfPaint(fWallSpaceETH, fFeetPerGallonETH):
    fExactGallonsETH = fWallSpaceETH / fFeetPerGallonETH
    iGallonsETH = int(fExactGallonsETH)
    if iGallonsETH < fExactGallonsETH:
        iGallonsETH = iGallonsETH + 1
    return iGallonsETH


def getLaborHours(fLaborHoursPerGallonETH, iGallonsETH):
    return fLaborHoursPerGallonETH * iGallonsETH


def getLaborCost(fLaborHoursETH, fLaborChargeETH):
    return fLaborHoursETH * fLaborChargeETH


def getPaintCost(iGallonsETH, fPaintPriceETH):
    return iGallonsETH * fPaintPriceETH


def getSalesTax(strStateETH):
    if strStateETH == "CT":
        return 0.06
    elif strStateETH == "MA":
        return 0.0625
    elif strStateETH == "ME":
        return 0.085
    elif strStateETH == "NH":
        return 0.0
    elif strStateETH == "RI":
        return 0.07
    elif strStateETH == "VT":
        return 0.06
    else:
        return 0.0

def showCostEstimate(strLastNameETH, strStateETH, iGallonsETH, fLaborHoursETH, fPaintCostETH, fLaborCostETH, fTaxRateETH, fTaxETH, fTotalETH):
    strOutputETH = "\nPaint Job Estimate for " + strLastNameETH + "\n"
    strOutputETH = strOutputETH + "State: " + strStateETH + "\n"
    strOutputETH = strOutputETH + "Gallons of paint: " + str(iGallonsETH) + "\n"
    strOutputETH = strOutputETH + "Hours of labor: " + format(fLaborHoursETH, ".1f") + "\n"
    strOutputETH = strOutputETH + "Paint cost:  $" + format(fPaintCostETH, ",.2f") + "\n"
    strOutputETH = strOutputETH + "Labor cost:  $" + format(fLaborCostETH, ",.2f") + "\n"
    strOutputETH = strOutputETH + "Tax rate:    " + str(fTaxRateETH) + "\n"
    strOutputETH = strOutputETH + "Sales tax:   $" + format(fTaxETH, ",.2f") + "\n"
    strOutputETH = strOutputETH + "Total cost:  $" + format(fTotalETH, ",.2f") + "\n"

    print(strOutputETH)

    # Write the same output to a file
    strFileNameETH = strLastNameETH + "_PaintJobOutput.txt"
    try:
        outputFileETH = open(strFileNameETH, "w")
        outputFileETH.write(strOutputETH)
        outputFileETH.close()
        print("The file was created:", strFileNameETH)
    except IOError:
        print("Error: the file", strFileNameETH, "could not be created.")


def main():
    fWallSpaceETH = getFloatInput("Enter square feet of the wall: ")
    fPaintPriceETH = getFloatInput("Enter paint price: ")
    fFeetPerGallonETH = getFloatInput("Enter feet per gallon of paint: ")
    fLaborHoursPerGallonETH = getFloatInput("Enter labor hours per gallon: ")
    fLaborChargeETH = getFloatInput("Enter painting labor charge per hour: ")

    strStateETH = input("Enter the state the job will take place in (example MA): ")
    strLastNameETH = input("Enter the customer's last name: ")

    iGallonsETH = getGallonsOfPaint(fWallSpaceETH, fFeetPerGallonETH)
    fLaborHoursETH = getLaborHours(fLaborHoursPerGallonETH, iGallonsETH)
    fLaborCostETH = getLaborCost(fLaborHoursETH, fLaborChargeETH)
    fPaintCostETH = getPaintCost(iGallonsETH, fPaintPriceETH)
    fTaxRateETH = getSalesTax(strStateETH)
    fTaxETH = (fPaintCostETH + fLaborCostETH) * fTaxRateETH
    fTotalETH = fPaintCostETH + fLaborCostETH + fTaxETH

    showCostEstimate(strLastNameETH, strStateETH, iGallonsETH, fLaborHoursETH, fPaintCostETH, fLaborCostETH, fTaxRateETH, fTaxETH, fTotalETH)


main()