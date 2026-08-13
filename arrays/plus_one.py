# Problem: Plus One
# Difficulty: Easy
# Link: https://leetcode.com/problems/plus-one/description/
# Time: O(n) | Space: O(1)
# Approach:
# Iterate from right to left, changing each 9 to 0. If the digit is not 9, increment it and return.

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for digit in range(len(digits)-1,-1, -1):
            if digits[digit] < 9: 
                digits[digit] +=1
                return digits
            else:
                digits[digit] = 0
        digits.insert(0, 1)
        return digits
        
