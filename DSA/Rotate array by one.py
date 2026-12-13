#Brute Force by using another array for rotating 1 element 
class Solution:
    def left_rotate_by_one(self,nums: list[int])->None:
        n=len(nums)
        if n<=1:
            return 
        temp=[0]*n
        #using temp array 
        for i in range(1,n):
            temp[i-1]=nums[i]
        temp[n-1]=nums[0]
        #coppy the temp into original 
        for i in range(n):
            nums[i]=temp[i]
if __name__=="__main__":
    nums=[1,2,3,4,5,6,7]
    sol=Solution()
    sol.left_rotate_by_one(nums)
    print(nums)    

#Optimal Approch for rotate array by K
nums=list(map(int,input("enter the numbers:").split()))
k=input()
nums.reverse()# total reverse the nums 
nums[:k]=reversed(nums[:k])
nums[k:]=reversed(nums[k:])
          


