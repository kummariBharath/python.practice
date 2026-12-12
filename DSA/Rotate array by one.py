#Brute Force by using another array for rotating 1 element 
class Solution:
    def left_rotate_by_one(self,nums: list[int])->None:
        n=len(nums)
        if n<=1:
            return 1
        temp=[0]*n
        #using temp array 
        for i in range(1,n):
            temp[i-1]=nums[i]
        temp[n-1]=nums[1]
        #coppy the temp into original 
        for i in range(n):
            nums[i]=temp[i]
