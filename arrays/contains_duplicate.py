# Problem: Contains Duplicate
# Difficulty: Easy
# Link: https://leetcode.com/problems/contains-duplicate/description/
# Time: O(n) | Space: O(n)
# Approach: 
# Use a set to compare its length with the nums array length


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums))!=len(nums)