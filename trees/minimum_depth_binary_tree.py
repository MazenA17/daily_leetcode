# Problem: Minimum Depth of Binary Tree
# Difficulty: Easy
# Link: https://leetcode.com/problems/minimum-depth-of-binary-tree/description/
# Time: O(n) | Space: O(n)
# Approach: 
# If the node does not have both children, return the height of the existing subtree plus one. 
# Otherwise, return one plus the minimum height of the left and right subtrees.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        if not (root.left and root.right): return 1 + self.minDepth(root.left or root.right)
        return 1 + min(self.minDepth(root.left), self.minDepth(root.right))