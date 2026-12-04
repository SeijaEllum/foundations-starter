"""
Name: (your name)
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

"""Learning Outcomes"""
#1. Being able to ask for and take in user inputs
#2. Being able to evaluate the sum of multiple inputs
#3. Being able to successfully write if/elif/else statements based on that sum

"""Full Student Instructions"""
#1. Ask the user for 5 seperate integer inputs
#2. Store the integers in a list
#3. Find and print the sum of the integers with the statement "The sum is:" , use if/else/elif statements to generate the correct outcomes for the steps below
#4. If the sum is greater than or equal to 20 and less than 40, print the numbers in ascending order with the statement "The integers in ascending order are:"
#5. If the sum is less than 20, print the mean with the statement "The mean is:"
#6. If the sum is greater than or equal to 40, print the statement "That's a big sum!"


"""Starter Code"""
def main():
    
    
Log in
Sign up for free
generate me the rest of the starter code for this assignment using this as a style guideline:
Absolutely! Please upload or paste:
The assignment instructions – what the program needs to do.
Your existing starter code – what you've already been given or written.
The style guideline – the example code or formatting you want me to follow.
I'll generate the remaining starter code while:
Matching the style, naming conventions, and formatting of your example.
Keeping the code consistent with the existing structure.
Following the assignment requirements.
Avoiding unnecessary complexity or adding features that weren't requested.
I'll make it look like a natural continuation of the code you already have.

Log in for more personalized help with writing, rewriting, and translation.

Log in

Sign up for free
"""
Name: (put your name here)
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

# imported modules
import statistics # lets us use mean, median, mode

# This is a global variable (seen by all local scopes)
grades = [0,0,0,0,0] # initialized with five zeros

# Task 1:
#  Complete the function "read_five_ints" below:
def read_five_ints():
    """ updates content of grades depending on the user's input

    Updates the values inside the global variable grades (list)
    with each of the user's 5 input ints.
    If the user inputs are not digits, it prints
    "Error in read_five_ints: input string is not for an integer",
    and if the input converted to int is outside of [0,10], prints
    "Error in read_five_ints: input integer outside of range".
    """
    for idx in range ( len(grades) ):
        # for each idx in 0, 1,... 4 do:
        # check if the input is not a digit print error
        # convert to int
        # check if the int is not in the interval [0 to 10] print error
        # add the int to grades at index idx

        pass

    #Anything with this indentation is NO LONGER inside the loop


# Task 2:
#  Complete the function "pick_averaging_method" below:
def pick_averaging_method():
    """ returns an average depending on the user's selection

    Obtains an average using either mean, median or mode,
    depending on user input.
    User should pick 'a' for mean, 'b' for median, 'c' for mode.
    Any other input prints
    'Error in pick_averaging_method: incorrect option picked'.
    """
    pass

# Task 3:
#  Complete the function "pick_visualization" below:
def pick_visualization(average):
    """ prints the result in a format that depends on the user's selection

    Prints the numeric average or prints in a special way
    depending on user input.
    User should pick '1' for print average, or '2' for plot average.
    Any other input prints
    'Error in pick_visualization: incorrect option picked'.
    """
    pass


# ---------------------------------------
# Do not modify anything below this line
# ---------------------------------------

# Do not modify this function
def print_list_and_average(average):
    print(f"The average of {grades} is {average}")

def plot_grades(average):
    print ("Annotated grades: ")
    prev = -1
    for g in grades:
        if prev < average < g:
            print("^", end="")
        if average > g:
            print(" ", end="")
        if average == g:
            print(f"({g})", end="")
        else:
            print(f"{g} ", end="")
        prev = g
    print()

# Do not modify this function
def main ():
    # calls the function and updates the grades
    read_five_ints()
    # this reorders the values in grades in increasing order
    grades.sort()
    print(f"Sorted grades: {grades}")
    # gets avg depending on selection
    avg = pick_averaging_method()
    # prints or 'plots' result
    pick_visualization(avg)
    print("The End")

# Do not modify these two lines
if __name__ == "__main__":
    main()
Here is the completed code for Tasks 1–3. I've kept the original structure, comments, and beginner-friendly Python style.

python

"""
Name: (put your name here)
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

# imported modules
import statistics # lets us use mean, median, mode

# This is a global variable (seen by all local scopes)
grades = [0,0,0,0,0] # initialized with five zeros

# Task 1:
#  Complete the function "read_five_ints" below:
def read_five_ints():
    """ updates content of grades depending on the user's input

    Updates the values inside the global variable grades (list)
    with each of the user's 5 input ints.
    If the user inputs are not digits, it prints
    "Error in read_five_ints: input string is not for an integer",
    and if the input converted to int is outside of [0,10], prints
    "Error in read_five_ints: input integer outside of range".
    """
    for idx in range ( len(grades) ):
        user_input = input("Enter an integer between 0 and 10: ")

        # check if the input is not a digit
        if not user_input.isdigit():
            print("Error in read_five_ints: input string is not for an integer")
            return

        # convert to int
        number = int(user_input)

        # check if the int is in the interval [0, 10]
        if number < 0 or number > 10:
            print("Error in read_five_ints: input integer outside of range")
            return

        # add the int to grades at index idx
        grades[idx] = number

    # Anything with this indentation is NO LONGER inside the loop


# Task 2:
#  Complete the function "pick_averaging_method" below:
def pick_averaging_method():
    """ returns an average depending on the user's selection

    Obtains an average using either mean, median or mode,
    depending on user input.
    User should pick 'a' for mean, 'b' for median, 'c' for mode.
    Any other input prints
    'Error in pick_averaging_method: incorrect option picked'.
    """
    option = input("Pick an averaging method (a = mean, b = median, c = mode): ")

    if option == 'a':
        return statistics.mean(grades)
    elif option == 'b':
        return statistics.median(grades)
    elif option == 'c':
        return statistics.mode(grades)
    else:
        print("Error in pick_averaging_method: incorrect option picked")
        return None


# Task 3:
#  Complete the function "pick_visualization" below:
def pick_visualization(average):
    """ prints the result in a format that depends on the user's selection

    Prints the numeric average or prints in a special way
    depending on user input.
    User should pick '1' for print average, or '2' for plot average.
    Any other input prints
    'Error in pick_visualization: incorrect option picked'.
    """
    option = input("Pick a visualization (1 = print average, 2 = plot average): ")

    if option == '1':
        print_list_and_average(average)
    elif option == '2':
        plot_grades(average)
    else:
        print("Error in pick_visualization: incorrect option picked")


# ---------------------------------------
# Do not modify anything below this line
# ---------------------------------------

# Do not modify this function
def print_list_and_average(average):
    print(f"The average of {grades} is {average}")

def plot_grades(average):
    print ("Annotated grades: ")
    prev = -1
    for g in grades:
        if prev < average < g:
            print("^", end="")
        if average > g:
            print(" ", end="")
        if average == g:
            print(f"({g})", end="")
        else:
            print(f"{g} ", end="")
        prev = g
    print()

# Do not modify this function
def main ():
    # calls the function and updates the grades
    read_five_ints()
    # this reorders the values in grades in increasing order
    grades.sort()
    print(f"Sorted grades: {grades}")
    # gets avg depending on selection
    avg = pick_averaging_method()
    # prints or 'plots' result
    pick_visualization(avg)
    print("The End")

# Do not modify these two lines
if __name__ == "__main__":
    main()
A few things to understand
Task 1: .isdigit() checks whether the input contains digits. int() converts the input into an integer. return stops the function if invalid input is entered.
Task 2: statistics.mean(), statistics.median(), and statistics.mode() calculate the three possible averages.
Task 3: The user's selection determines whether print_list_and_average() or plot_grades() is called.
One important note: The code above follows the assignment's requested error messages, but the provided main() continues running even if Task 1 encounters invalid input. You may want to check with your instructor whether invalid input should cause the program to stop or ask again. Also, statistics.mode() returns the first occurring mode when there are multiple tied values in modern Python.

for this program: """
Name: (your name)
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

"""Learning Outcomes"""
#1. Being able to ask for and take in user inputs
#2. Being able to evaluate the sum of multiple inputs
#3. Being able to successfully write if/elif/else statements based on that sum

"""Full Student Instructions"""
#1. Ask the user for 5 seperate integer inputs
#2. Store the integers in a list
#3. Find and print the sum of the integers with the statement "The sum is:" , use if/else/elif statements to generate the correct outcomes for the steps below
#4. If the sum is greater than or equal to 20 and less than 40, print the numbers in ascending order with the statement "The integers in ascending order are:"
#5. If the sum is less than 20, print the mean with the statement "The mean is:"
#6. If the sum is greater than 40, print the statement "That's a big sum!"


"""Starter Code"""
def main():
    
    def your_five_integers():
        
# Task 1:
# Get 5 integer inputs and store them in a list

# Task 2:
# Find and print the total of the integers

# Task 3:
# Based on the sum, determine what action to do
        
        
if __name__ == "__main__":
    main()


"""Example Solution"""

def main ():

    def your_five_integers():
        
# Task 1:
"""Ask user for five integer inputs and store them in a list"""

# Create an empty list to store the five integers
        integers = []

# Ask the user to enter five integers
        for i in range(5):
            while True:
                integer = int(input("Enter an integer: "))
                integers.append(integer)
                break
            
        return integers

# Store in the list
    integers = your_five_integers()
    
# Task 2:
"""Find and print the sum of the five integers"""

# Find the sum of the integers
    total = sum(integers)

# Print the sum of the integers
    print("The sum is:", total)
    
# Task 3: 
    
"""Based on the sum: either sort the integers, find the mean, or print "That's a big sum!" """

# If the sum is greater than or equal to 20 and less than 40
    if total >= 20 and total < 40:
        integers.sort()
        print("The integers in ascending order are:", integers)

# If the sum is less than 20
    elif total < 20:
        mean = total / 5
        print("The mean is:", mean)

# If the sum is greater than or equal to 40
    else:
        print("That's a big sum!")

if __name__ == "__main__":
    main()
Here is the completed starter code, following the same formatting, indentation, comments, and beginner-friendly coding style as your example solution.

python

"""
Name: (your name)
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

"""Learning Outcomes"""
#1. Being able to ask for and take in user inputs
#2. Being able to evaluate the sum of multiple inputs
#3. Being able to successfully write if/elif/else statements based on that sum

"""Full Student Instructions"""
#1. Ask the user for 5 seperate integer inputs
#2. Store the integers in a list
#3. Find and print the sum of the integers with the statement "The sum is:" , use if/else/elif statements to generate the correct outcomes for the steps below
#4. If the sum is greater than or equal to 20 and less than 40, print the numbers in ascending order with the statement "The integers in ascending order are:"
#5. If the sum is less than 20, print the mean with the statement "The mean is:"
#6. If the sum is greater than 40, print the statement "That's a big sum!"


"""Starter Code"""
def main():

    def your_five_integers():

        # Task 1:
        """Ask user for five integer inputs and store them in a list"""

        # Create an empty list to store the five integers
        integers = []

        # Ask the user to enter five integers
        for i in range(5):
            integer = int(input("Enter an integer: "))
            integers.append(integer)

        return integers

    # Store in the list
    integers = your_five_integers()

    # Task 2:
    """Find and print the sum of the five integers"""

    # Find the sum of the integers
    total = sum(integers)

    # Print the sum of the integers
    print("The sum is:", total)

    # Task 3:
    """Based on the sum: either sort the integers, find the mean, or print "That's a big sum!" """

    # If the sum is greater than or equal to 20 and less than 40
    if total >= 20 and total < 40:
        integers.sort()
        print("The integers in ascending order are:", integers)

    # If the sum is less than 20
    elif total < 20:
        mean = total / 5
        print("The mean is:", mean)

    # If the sum is greater than or equal to 40
    else:
        print("That's a big sum!")


if __name__ == "__main__":
    main()
Important detail
Your instructions have a small inconsistency:
Step 6 says greater than 40.
The example solution uses greater than or equal to 40.
I followed the example solution, so a sum of exactly 40 will print "That's a big sum!".
If your instructor wants exactly 40 handled differently, that last condition will need to change.

give me starter code, not the solution I already have the sllution
Got it! Here's the starter code only, with the original instructions and function structure preserved. I've left the tasks incomplete with pass so you can fill them in yourself.

python

"""
Name: (your name)
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

"""Learning Outcomes"""
#1. Being able to ask for and take in user inputs
#2. Being able to evaluate the sum of multiple inputs
#3. Being able to successfully write if/elif/else statements based on that sum

"""Full Student Instructions"""
#1. Ask the user for 5 separate integer inputs
#2. Store the integers in a list
#3. Find and print the sum of the integers with the statement "The sum is:", use if/else/elif statements to generate the correct outcomes for the steps below
#4. If the sum is greater than or equal to 20 and less than 40, print the numbers in ascending order with the statement "The integers in ascending order are:"
#5. If the sum is less than 20, print the mean with the statement "The mean is:"
#6. If the sum is greater than 40, print the statement "That's a big sum!"


"""Starter Code"""
def main():

    def your_five_integers():

    # Task 1:
    # Get 5 integer inputs and store them in a list

        pass

    # Store the integers in a list
    integers = your_five_integers()

    # Task 2:
    # Find and print the total of the integers

    pass

    # Task 3:
    # Based on the sum, determine what action to do

    pass
        
        
if __name__ == "__main__":
    main()


"""Example Solution"""

def main ():

    def your_five_integers():
        
# Task 1:
"""Ask user for five integer inputs and store them in a list"""

# Create an empty list to store the five integers
        integers = []

# Ask the user to enter five integers
        for i in range(5):
            while True:
                integer = int(input("Enter an integer: "))
                integers.append(integer)
                break
            
        return integers

# Store in the list
    integers = your_five_integers()
    
# Task 2:
"""Find and print the sum of the five integers"""

# Find the sum of the integers
    total = sum(integers)

# Print the sum of the integers
    print("The sum is:", total)
    
# Task 3: 
    
"""Based on the sum: either sort the integers, find the mean, or print "That's a big sum!" """

# If the sum is greater than or equal to 20 and less than 40
    if total >= 20 and total < 40:
        integers.sort()
        print("The integers in ascending order are:", integers)

# If the sum is less than 20
    elif total < 20:
        mean = total / 5
        print("The mean is:", mean)

# If the sum is greater than or equal to 40
    else:
        print("That's a big sum!")

if __name__ == "__main__":
    main()