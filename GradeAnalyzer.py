# Name: Evan Hampton
# Assignment: Grade Analyzer
# Reflection:
#   What I liked about this assignment: even though it was tough coming up with a way to drop the lowest grade was a fun challenge.
#   What I struggled with: I kept overthinking the averaging numbers part but it turned out to be a very simple solution. I also couldn't get it to display any grade below a D- for a while but it was a simple mistake.
#   How I figured out how to drop the lowest grade and how many if statements: I went with a system where if the person selects Y it checks between each other to find the lowest number out of the 4 and it drops the lowest one. there was only 2 if statements in it, but if were counting elif statements there's 5 total.
#   3 things I learned:
#     1. how to better use <, >, <= and >=.
#     2. handling several inputs into an equation.
#     3. figuring out how to drop the number or not.

# Ask for the name and the 4 test scores
sNameEH = input("Enter the person's name: ")
iTest1EH = int(input('Enter test score 1: '))
iTest2EH = int(input('Enter test score 2: '))
iTest3EH = int(input('Enter test score 3: '))
iTest4EH = int(input('Enter test score 4: '))
sDropEH = input('Drop the lowest grade? (Y or N): ')

# Make sure no test is negative
if iTest1EH < 0 or iTest2EH < 0 or iTest3EH < 0 or iTest4EH < 0:
    print('Test scores must be greater than 0')
    exit()

# Add up all 4 scores
iTotalEH = iTest1EH + iTest2EH + iTest3EH + iTest4EH

# Check the drop answer
if sDropEH == 'Y' or 'y':
    # Find the lowest score and take it out of the total
    if iTest1EH <= iTest2EH and iTest1EH <= iTest3EH and iTest1EH <= iTest4EH:
        iTotalEH = iTotalEH - iTest1EH
    elif iTest2EH <= iTest3EH and iTest2EH <= iTest4EH:
        iTotalEH = iTotalEH - iTest2EH
    elif iTest3EH <= iTest4EH:
        iTotalEH = iTotalEH - iTest3EH
    else:
        iTotalEH = iTotalEH - iTest4EH
    iCountEH = 3
elif sDropEH == 'N' or 'n':
    iCountEH = 4
else:
    print('Enter Y or N to Drop the Lowest Grade.')
    exit()

# Average calculation
fAverageEH = iTotalEH / iCountEH

# Letter grades
if fAverageEH >= 97.0:
    sGradeEH = 'A+'
elif fAverageEH >= 94.0:
    sGradeEH = 'A'
elif fAverageEH >= 90.0:
    sGradeEH = 'A-'
elif fAverageEH >= 87.0:
    sGradeEH = 'B+'
elif fAverageEH >= 84.0:
    sGradeEH = 'B'
elif fAverageEH >= 80.0:
    sGradeEH = 'B-'
elif fAverageEH >= 77.0:
    sGradeEH = 'C+'
elif fAverageEH >= 74.0:
    sGradeEH = 'C'
elif fAverageEH >= 70.0:
    sGradeEH = 'C-'
elif fAverageEH >= 67.0:
    sGradeEH = 'D+'
elif fAverageEH >= 64.0:
    sGradeEH = 'D'
elif fAverageEH >= 60.0:
    sGradeEH = 'D-'
else:
    sGradeEH = 'F'

# Show the results
print('Name:', sNameEH)
print('Average:', format(fAverageEH, '.1f'))
print('Letter Grade:', sGradeEH)