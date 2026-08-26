# Problem: Search in a Binary Search Tree
# Difficulty: Easy
# Link: https://leetcode.com/problems/search-in-a-binary-search-tree/
# Time: O(n) | Space: O(1)
# Approach: 
# Compare the key with the current node. If it is less, visit the left subtree. 
# Otherwise, visit the right subtree. Return root if the key is not found (None).

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        while root:
            if root.val < val: root = root.right
            elif root.val > val: root = root.left
            else: return root
        return root