#Pattern 1: Square Pattern
n=int(input("eneter the size:"))
for i in range(n):
    for j in range(n):
        print("*",end=" ") # this print statement is used to print asterisks in the same line with no space in between
    print()# this print statement is used to move to the next line after printing each row of asterisks 

#Pattern 2: Right-Angled Triangle Pattern
n=int(input("enter the size:"))
for i in range(n):       #print rows
    for j in range(i+1): #print asterisks in increasing order for each row
        print("*",end=" ")
    print()

#Pattern 3 : Right-Angles Triangle with value instead of "*"
n=int(input("enter the size:"))
for i in range(n):
    for j in range(1,i+1):
        print(j,end=" ")
    print()    