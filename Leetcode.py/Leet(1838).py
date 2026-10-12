class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int: 
        nums.sort()
        left=0
        window_sum=0
        ans=0
        for right in range(len(nums)): 
            window_sum+=nums[right]
            cost=nums[right]*(right-left+1)-window_sum
            while cost>k:
                window_sum-=nums[left]  
                left+=1
                cost=nums[right]*(right-left+1)-window_sum
            ans=max(ans,right-left+1) 
        return ans           

        
    


    
