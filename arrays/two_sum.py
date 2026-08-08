# Problem: Two Sum
# Difficulty: Easy
# Link: https://leetcode.com/problems/two-sum/
# Time: O(n) | Space: O(n)
# Approach: 
# Use a dictionary to map values to their indices while searching for the complement.

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            if nums[i] not in seen:
                seen[target - nums[i]] = i
            else:
                return [seen[nums[i]], i]

