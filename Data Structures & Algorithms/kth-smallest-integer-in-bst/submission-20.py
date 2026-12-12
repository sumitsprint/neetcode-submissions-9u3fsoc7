# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        c = 0
        r = None

        def inorder(node):
            nonlocal c, r
            if not node:
                return None

            inorder(node.left)
            c += 1
            if c == k:
                r = node.val
                
                return r

            
            inorder(node.right) 

        inorder(root)
        return r       






        