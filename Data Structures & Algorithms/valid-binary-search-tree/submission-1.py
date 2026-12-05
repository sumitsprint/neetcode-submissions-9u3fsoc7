# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node, minVal, maxVal):
        # minVal: the minimum allowed value for this node.
        # maxVal: the maximum allowed value for this node.

            if not node:
                return True
            if node.val <= minVal or node.val >= maxVal:
                return False 
            left = valid(node.left, minVal, node.val)
            right = valid(node.right, node.val, maxVal)   
            return left and right
        return valid(root, float('-inf'), float('inf'))     









        

        
        