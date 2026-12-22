from unittest import result


class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        matrix=[]
        num=1
        for r in range(n):
            row=[]
            for i in range(n):
                row.append(num)
                num+=1
            matrix.append(row) 
        top=0
        bottom=len(matrix)-1
        left=0
        right=len(matrix[0])-1
        result=[]
        while top<=bottom and left<=right:
            for i in range(left,right+1):
                result.append(matrix[top][i])
            top+=1

            for i in range(top,bottom+1):
                result.append(matrix[i][right])
            right-=1

            if top<=bottom:
                for i in range(right,left-1,-1):
                    result.append(matrix[bottom][i])
                bottom-=1
            if left<=right:
                for i in range(bottom,top-1,-1):
                    result.append(matrix[i][left])
                left+=1
        return result
#creating an object of the class
obj=Solution()
#calling the method with n=3
result=obj.generateMatrix(3)
print(result) 


