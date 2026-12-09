# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = None
        c = 0

        def inorder(node):
            nonlocal res, c
            if node is None or res is not None:
                return

            inorder(node.left)
            c += 1
            if c == k:
                res = node.val
                return 
                
            inorder(node.right)

        inorder(root)
        return res
        