# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node, maxv, minv):
            if not node:
                return True
            if node.val >= maxv or node.val <= minv:
                return False
            left = valid(node.left, node.val, minv)
            right = valid(node.right, maxv, node.val)
            return left and right
            
                

        return valid(root, float('inf'), float('-inf'))
        