# List counting grades
grades = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}

# Reading and creating a new user to add
Data = open("Data.txt", "r")
Usernum = len(Data.readline()) + 1

def UnweightedGPA(grades):

# counting all grades recieved
    totalgrade = sum(grades.values())

#counting the value of each grade recieved
    numerator = 4 * grades['A'] + 3 * grades['B'] + 2 * grades['C'] + grades['D']

# formula for unweighted GPA
    unweighted = numerator / totalgrade

# prints unqeighted GPA
    return unweighted

def weightedGPA (grades, semesters):

# Making su maximum Honors/AP/IB counted each semester is 4
    grades['A'] = min(grades['A'], 4*semesters)
    grades['B'] = min(grades['B'], 4*semesters-grades['A'])
    grades['C'] = min(grades['C'], 4*semesters-(grades['A'] + grades['B']))

# Adding the extra value of Honors/AP/IB classes taken to GPA
    ex_num = (0.25* (4 * grades['A'] + 3 * grades['B'] + 2 * grades['C']))/32

# formula for weighted GPA
    weighted = UnweightedGPA(grades) + ex_num

# prints weighted GPA
    return weighted

# User iput questions for unweighted GPA
print('Enter your grades to check your unweighted GPA:')
print()
grades['A'] = int(input("How many total A's did you recieve in all completed semesters? "))
grades['B'] = int(input("Total B's? "))
grades['C'] = int(input("Total C's? "))
grades['D'] = int(input("Total D's? "))
grades['F'] = int(input("Total F's? "))
print()

#Given unweighred GPA
print('Your unweighted GPA is: ' + str(UnweightedGPA(grades)))
print()

# user input questions for weighted GPA
print('Enter your grades to check your weighted GPA:')
print()
semesters = int(input("How many semesters have you completed? "))
print()
grades['A'] = int(input("How many A's did you recieve in all Honors/AP/IB classes you have taken? "))
grades['B'] = int(input("Total B's? "))
grades['C'] = int(input("Total C's? "))
grades['D'] = int(input("Total D's? "))
grades['F'] = int(input("Total F's? "))

# Given weighted GPA
print('Your weighted GPA is: ' + str(weightedGPA(grades, semesters)))

# storing user's GPA data
Data = open("Data.txt", "a")
Data.write("User" + str(Usernum) + ": " + str(UnweightedGPA(grades)) + ' ' + str(weightedGPA(grades, semesters)) + "\n")
Data.close()