#Brute Force solution (75 ms with O(n ) complexity  )
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]: 
        p=[]
        q=[]
        x=[]
        for i in range(len(nums)):
            if nums[i]>0:
                p.append(nums[i])
            else:
                 q.append(nums[i])     
        for i in range(len(p)):
            nums[2*i]=p[i]
            nums[2*i+1]=q[i]
        return nums        
        