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