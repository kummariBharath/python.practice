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
    for j in range(1,i+2):
        print(j,end=" ")
    print()    

#Pattern 4 : Right -Angled with printing same row numbers 
n=int(input("enter the size:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end=" ")    
    print()    

#Pattern 5: Reveresed right angle triangle
n=int(input("enter the size:"))
for i in range(n-1,-1,-1):
    for j in range(i+1): # i+1 is beacuse we want to print the number of asterisks equal to the current row number + 1
        print("*",end=" ")
    print()

# Pattern 6: Reverse of pattern 3 (rat with numbers) 
n=int(input("enter the size:"))
for i in range(n-1,-1,-1):
    for j in range(1,i+2):
        print(j,end=" ")
    print()    

# Pattern 7: