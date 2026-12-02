# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []

        q = deque([root])
        r = []

        while q:
            level_size = len(q)
            right_most = None
            for _ in range(level_size):
                node = q.popleft()
                right_most = node.val
                
                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            r.append(right_most)
        return r                

                
                    
        