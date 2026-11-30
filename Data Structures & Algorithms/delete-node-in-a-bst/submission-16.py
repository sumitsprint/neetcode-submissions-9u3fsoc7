
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None

        curr = root
        dummy = curr
        parent = None

        # Search for the node
        while curr:
            if key > curr.val:
                parent = curr
                curr = curr.right

            elif key < curr.val:
                parent = curr
                curr = curr.left

            else:
                break

        # Key not found
        if curr is None:
            return dummy

        # Case 1: Node has two children
        if curr.left and curr.right:
            successor_parent = curr
            successor = curr.right

            # Find the smallest node in right subtree
            while successor.left:
                successor_parent = successor
                successor = successor.left

            # Replace curr's value with successor's value
            curr.val = successor.val

            # Delete successor from its original position
            if successor_parent.left == successor:
                successor_parent.left = successor.right
            else:
                successor_parent.right = successor.right

            return dummy

        # Case 2: Node has zero or one child
        child = curr.left if curr.left else curr.right

        # Deleting the root
        # the node we're deleting might be the root itself.
        if parent is None:
            return child

        # Deleting a non-root node
        if parent.left == curr:
            parent.left = child
        else:
            parent.right = child

        return dummy
