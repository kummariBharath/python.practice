r=int(input("enter"))
triangle=[]
for row in range(r+1):
    current_row = [1]*(row+1)
    for col in range(1,row):
        current_row[col] = triangle[row-1][col-1] + triangle[row-1][col]
    triangle.append(current_row) 

print(triangle[4]) 
