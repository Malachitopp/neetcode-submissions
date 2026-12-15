# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0 

        def dfs(root, maxSeen):
            nonlocal count
            if not root:
                return 0
            
            if root.val >= maxSeen:
                count += 1 
            maxSeen = max(maxSeen, root.val) 
            left = dfs(root.left, maxSeen) 
            right = dfs(root.right, maxSeen) 

        dfs(root, -float('inf')) 
        return count 