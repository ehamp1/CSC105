# Name: Evan Hampton
# Assignment: Temperature Converter
# Reflection: 
#   What I liked about this assignment:
# I liked messing with different numbers and converting them while testing.
#
#   What I struggled with:
# I couldn't get it to properly display the correct scale for a while but then I realized I had both single and double quotes very close together. fixed that and neatened it up and it started working a lot smoother.
#
#   Explain how the if/else and if/elif/else works and how they differ.
#   Which one did you code for this assignment?
# if/else and if/elif/else work very similar except if/else is for more linear choices, and if/elif/else is for when you need more choices when the other ones don't work. I did if/else because the questions are asked one after another and there's only 2 outcomes (celsius or fahrenheit).
#
#   Share 3 things you learned on this assignment:
# 1. Working with single and double quotes together.
# 2. properly putting a if/else inside of another if/else.
# 3. handling using different equations based on the input.

#Welcome message
print("Welcome to the Temperature Converter Evan!")

#Prompt for temperature
fTempEnteredEH = float(input("Enter a temperature: "))

#Ask which scale temperature is in
strUnitEH = input("Is that temperature F for Fahrenheit or C for Celsius? ")

#Fahrenheit to Celsius
if strUnitEH == "F" or strUnitEH == "f":
    if fTempEnteredEH > 212:
        print("Temp can not be > 212")
    else:
        fCelsiusEH = (5.0 / 9) * (fTempEnteredEH - 32)
        print("The Celsius equivalent is:", format(fCelsiusEH, ".1f"))
else:
    #Celsius to Fahrenheit
    if strUnitEH == "C" or strUnitEH == "c":
        if fTempEnteredEH > 100:
            print("Temp can not be > 100")
        else:
            fFahrenheitEH = ((9.0 / 5.0) * fTempEnteredEH) + 32
            print("The Fahrenheit equivalent is:", format(fFahrenheitEH, ".1f"))
    else:
        #Anything else
        print("You must enter a F or C")