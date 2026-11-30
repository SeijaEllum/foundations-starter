#These are the code loops and print statements that will be printed out for the matching cards.
#Code loop A will be matched with Print Statement 5, Code loop B will be matched with Print Statement 3, and so on.
#Print statements will not be printed commented out, done here for ease of running and checking code.

"""Code loop A"""
def n_test():
    
    for n in range(1, 41):
        if n % 2 == 1:
            if n % 3 == 0:
                if n % 5 != 0:
                    print("The integers meeting these conditions are: ", n)

"""Print statement 5"""
# The integers meeting these conditions are:  3
# The integers meeting these conditions are:  9
# The integers meeting these conditions are:  21
# The integers meeting these conditions are:  27
# The integers meeting these conditions are:  33
# The integers meeting these conditions are:  39

"""Code loop B"""
def x_test():
    
    for x in range(1, 22):
        if x % 2 == 1:
            if x % 3 == 0:
                if x % 5 != 0:
                    print("The integers meeting these conditions are: ", x)

"""Print statement 3"""
# The integers meeting these conditions are:  3
# The integers meeting these conditions are:  9
# The integers meeting these conditions are:  21

"""Code loop C"""
def m_test():
    
    for m in range(1,20):
        if m % 2 != 1:
            if m % 7 == 0:
                if m % 5 != 0:
                    print("The integers meeting these conditions are: ", m)
                    
"""Print statement 2"""
#The integers meeting these conditions are:  14

"""Code loop D"""
def q_test():
    for q in range(1,41):
        if m % 2 == 1:
            if q % 3 == 0:
                if q % 5 != 0:
                    print("The integers meeting these conditions are: ", q)


"""Print statement 1"""
#NameError: name 'm' is not defined

"""Code loop E"""
def y_test():     
    for y in range(1, 22):
        if y % 2 == 1:
            if y % 3 == 0:
                if y % 5 != 0:
                    print("The integers meeting these conditions are: ", y)

"""Print statement 4"""
#IndentationError: expected an indented block after 'if' statement

"""Code loop F"""
def z_test():
    for z in range(1,55):
        if z % 8 == 0:
            if z % 5 != 0:
                print("The integers meeting these conditions are: ", z)


"""Print statement 7"""
#The integers meeting these conditions are: 8
#The integers meeting these conditions are: 16
#The integers meeting these conditions are: 24
#The integers meeting these conditions are: 32

"""Code loop G"""
def k_test():
    for k in range(3,22):
        if k % 2 == 1:
            if k % 3 == 0:
                if k % 5 != 0:
                    print("The integers meeting these conditions are: ", k)

"""Print statement 6"""
# The integers meeting these conditions are:  9
# The integers meeting these conditions are:  21

def main():
    #n_test()
    #x_test()
    #m_test()
    #q_test()
    #y_test()
    #z_test()
    #k_test()