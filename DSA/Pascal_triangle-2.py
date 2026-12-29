class Solution:
    def pascalTriangleII(self, r):
        triangle=[]
        for row in range(r): #r+1 is used because we want to include the r-th row (0-indexed)
            current_row = [1]*(row+1)
            for col in range(1,row):
                current_row[col] = triangle[row-1][col-1] + triangle[row-1][col]
            triangle.append(current_row) 
        return triangle[r-1]   
c=Solution() 
x=c.pascalTriangleII(4)      
print(x)