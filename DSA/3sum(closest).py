class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        i = 0
        best_sum = nums[0] + nums[1] + nums[2]
        for i in range(len(nums) - 2):
            left = i+1
            right = len(nums) - 1
            while left < right :
                current_sum = nums[i] + nums[left] + nums[right]
                cur_diff = abs(target - current_sum)
                prev_diff = abs(target - best_sum)
                
                if cur_diff < prev_diff:
                    best_sum = current_sum 
                elif cur_diff == prev_diff and current_sum < best_sum:
                    best_sum = current_sum
                
                if current_sum == target:
                    return current_sum

                elif current_sum < target:
                    left+=1
                
                elif current_sum > target:
                    right-=1
        return best_sum     

c=Solution()
print(c.threeSumClosest([-1,2,1,-4], 1)) #Time complexity: O(n^2)[ sorting-O(nlogn) + traversal-O(n^2) ], 
                                         #Space complexity: O(1)
#Approach: Sort the array and use two pointers to find the closest sum to the target. Update the best sum whenever a closer sum is found.
""" 
### Approach: Sorting + Two Pointers

1. Sort the array to enable the two-pointer technique.
2. Initialize `best_sum` using the first three elements as the initial closest sum.
3. Iterate through the array, fixing one element using index `i`.
4. Initialize two pointers:
   - `left = i + 1`
   - `right = len(nums) - 1`
5. Calculate the current triplet sum using `nums[i] + nums[left] + nums[right]`.
6. Calculate the absolute difference between the current sum and target.
7. Compare it with the absolute difference of `best_sum`:
   - If the current difference is smaller, update `best_sum`.
   - If both differences are equal, update only if `current_sum` is smaller.
8. If the current sum equals the target, return immediately.
9. If the current sum is smaller than target, move `left` forward to increase the sum.
10. If the current sum is greater than target, move `right` backward to decrease the sum.
11. Return `best_sum` after completing the traversal.


- **Auxiliary Space Complexity:** O(1), ignoring sorting implementation details.

### Key Learning

Sorting + Two Pointers helps efficiently explore triplets without checking every possible combination. Always compare absolute differences 
and handle equal differences using the smaller sum.
"""
