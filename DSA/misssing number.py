class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        sum=0
        for i in range(n):
            sum+=nums[i]
        ex_sum=n*(n+1)//2
        return ex_sum-sum  