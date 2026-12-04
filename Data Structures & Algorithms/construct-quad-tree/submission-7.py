"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        n = len(grid)
        def build(r1, c1, r2, c2):
            first = grid[r1][c1]
            same = True

            for r in range(r1, r2+1):
                for c in range(c1, c2+1):
                    if grid[r][c] != first:
                        same = False
                        break 
                if not same:
                    break

            if same:
                return Node(first==1, True, None, None, None, None)
            mid_r = (r1 + r2) // 2
            mid_c = (c1 + c2) // 2
            topLeft = build(r1, c1, mid_r, mid_c)  
            topRight = build(r1, mid_c + 1, mid_r, c2) 
            bottomLeft = build(mid_r + 1, c1, r2, mid_c)
            bottomRight = build(mid_r + 1, mid_c + 1, r2, c2) 
            return Node(True, False, topLeft, topRight, bottomLeft, bottomRight)
        return build(0,0,n-1,n-1)    
               
            
                
                        
 
                    
            

            
        
