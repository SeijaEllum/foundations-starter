"""Learning goals"""
#1. Being able to trace code loops and decide what print statement or error statement they will result in
#2. Physically matching the loops and statements together to see them flow together
#3. Take in instructor feedback and correct and explain any errors

"""Step-by-Step Instructor Guide"""
#1. Print out as many copies of the Code loops and Print statements as needed, mix them together in bags
#2. Give each student or group a bag, instruct them to look at the loops and decide what they think the corresponding print statement will be
#3. The students then match the loop and statement they believe correspond and continue until all are matched
#4. The instructor checks their work and tells which, if any, are wrong
#5. If any are wrong, the students repeat until they have them all right, and then tell the instructor where they went wrong with each incorrect match

"""Notes"""
#Would help students make less mistakes when both tracing and debugging loops, by practicing working through different loop structures and understanding the results they would produce.
#Having students trace the code before matching it to an output also helps address misunderstandings about loop behavior and errors.
#The instructor's feedback also gives students an opportunity to explain and correct their reasoning.

"""Materials List"""
#1. These code loops and print statements will be printed out and cut up
#2. The print statements won't be printed commented out, just done here for ease of running
#3. Each student or student group receives a bag with all of the loops and statements mixed together
#4. The instructor has a sheet that has the correct matches: Code loop A with Print statement 5 etc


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
    for k in range(3,21):
        if k % 2 == 1:
            if k % 3 == 0:
                if k % 5 != 0:
                    print("The integers meeting these conditions are: ", k)

"""Print statement 6"""
# The integers meeting these conditions are:  3
# The integers meeting these conditions are:  9

def main():
    #n_test()
    #x_test()
    #m_test()
    #q_test()
    #y_test()
    #z_test()
    #k_test()
    
if __name__ == "__main__":
    main()
