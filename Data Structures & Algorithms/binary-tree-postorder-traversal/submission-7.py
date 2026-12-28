# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        r = []
        def pos(root):
            if not root:
                return

            pos(root.left)
            pos(root.right)
            r.append(root.val)    

        pos(root)
        return r        
        