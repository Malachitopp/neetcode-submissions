# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        # we need to track the node values in a path in a string? 
        
        def dfs(root, toLeaf):
            # dfs should return the current at each node 
            if not root:
                return "0"
            nodeVal = root.val
            toString = str(nodeVal) 
            left = dfs(root.left, toLeaf + toString)
            right = dfs(root.right,toLeaf + toString) 

            if not root.left and not root.right:
                return toLeaf + toString

            return str( int(left) + int(right) )
        
        return int(dfs(root, "")) 