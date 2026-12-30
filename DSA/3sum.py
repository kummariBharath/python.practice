class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        i=0
        left=i+1
        right=len(nums)-1
        result=[]
        for i in range(len(nums)-2):
            while left<right:
                total=nums[i]+ nums[j] + nums[k]
                if total < 0 :
                    left+=1
                if total > 0 :
                    right-=1
                if total == 0 :
                    result.append([i,j,k])