# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        output = 0 
        def dfs(node, maxSeen ):
            nonlocal output 
            if not node:
                return 0 

            if node.val >= maxSeen:
                output += 1 
                      

            maxSeen = max(maxSeen, node.val)  
            dfs(node.left, maxSeen)
            dfs(node.right, maxSeen)

        
        dfs(root, root.val) 
        return output