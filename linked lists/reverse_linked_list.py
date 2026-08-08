# Problem: Reverse Linked List
# Difficulty: Easy
# Link: https://leetcode.com/problems/reverse-linked-list/?envType=problem-list-v2&envId=linked-list
# Time: O(n) | Space: O(1)
# Approach: 
# Use previous, current, and next pointers to preserve node references while reversing the list.


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, curr
        while curr:
            ahead, curr.next, prev = curr.next, prev,  curr
            curr = ahead
        return prev

