# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        output =0 
        def dfs(node):
            if not node:
                return 0
            
            

            output = 1 + max( dfs(node.left), dfs(node.right))

            return output

        return dfs(root )