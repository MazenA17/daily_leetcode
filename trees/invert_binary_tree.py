# Problem: Invert Binary Tree
# Difficulty: Easy
# Link: https://leetcode.com/problems/invert-binary-tree/description/
# Time: O(n) | Space: O(n)
# Approach: 
# Swap left and right nodes recursively, ignoring leaf node descendents.


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: return
        root.left, root.right = root.right, root.left
        self.invertTree(root.right)
        self.invertTree(root.left)
        return root