# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        r = []

        def ini(root):
            if root is None:
                return None
            ini(root.left)
            r.append(root.val)
            ini(root.right)

        ini(root)
        return r
            
            
        