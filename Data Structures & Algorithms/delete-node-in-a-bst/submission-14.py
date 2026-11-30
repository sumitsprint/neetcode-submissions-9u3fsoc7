# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None


        curr = root
        parent = None

        while curr:
            if key > curr.val:
                parent = curr
                curr = curr.right

            elif key < curr.val:
                parent = curr
                curr = curr.left

            else:
                break

        if curr is None:
            return root

        # node has 2 children

        if curr.left and curr.right:
            successor_parent = curr
            successor = curr.right

            while successor.left:
                successor_parent = successor
                successor = successor.left

            curr.val = successor.val

            if successor_parent.left == successor:
                successor_parent.left = successor.right

            else:
                successor_parent.right = successor.right

            return root

        child =  curr.right if curr.right else curr.left 

        if parent is None:
            return child

        if parent.left == curr:
            parent.left = child

        else:
            parent.right = child

        return root               
        
                

                
                        


        
            

        
                    
        
                
                
                    
                        
        