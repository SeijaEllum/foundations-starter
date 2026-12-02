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
#1. 


"""Starter Code"""



"""Example Solution"""

#imported modules
import statistics #how we use mean, median, mode

def main ():
    
# Task 1:
# complete the function input_five_integers here

    def read_five_numbers():   

# Create an empty list to store the five integers
        numbers = []

# Ask the user to enter five integers
        for i in range(5):
            while True:
                number = int(input("Enter an integer: "))
                numbers.append(number)
                break
            
        return numbers

# Calculate the sum of the five integers
    numbers = read_five_numbers()

# Find the sum
    total = sum(numbers)

# Print the sum
    print("The sum is:", total)

# Determine what to do based on the sum
    if total >= 20 and total < 40:
        numbers.sort()
        print("The integers in ascending order are:", numbers)

    elif total < 20:
        mean = total / 5
        print("The average is:", mean)

    else:
        print("That's a big sum!")

if __name__ == "__main__":
    main()