# Problem: Linked List Cycle
# Difficulty: Easy
# Link: https://leetcode.com/problems/linked-list-cycle/description/
# Time: O(n) | Space: O(1)
# Approach: 
# Use tortoise and hare pointers, with the hare moving twice as fast as the tortoise. If they meet, a cycle exists.


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        tortoise = hare = head
        while hare and hare.next:
            tortoise = tortoise.next
            hare = hare.next.next
            if tortoise == hare: return True
        return False