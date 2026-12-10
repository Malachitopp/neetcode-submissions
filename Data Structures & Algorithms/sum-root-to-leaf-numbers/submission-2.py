# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        
        def dfs( root, toLeaf ):
            if not root:
                return "0"
            
            toString = str(root.val) 

            left = dfs(root.left, toLeaf + toString) 
            right = dfs(root.right, toLeaf + toString) 
        
            if not root.left and not root.right:
                return toLeaf + toString 
            # we are at a node in the middle  
            return str( int(left) + int(right ))

        return int(dfs(root, "")) 
