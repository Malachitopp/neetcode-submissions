# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        prev, res = None, float('inf')

        def dfs(root):
            nonlocal prev, res
            #in order traversal because the ans must be 2 adj nodes 
            if not root:
                return 
            
            dfs(root.left) 
            if prev:
                res = min(res, root.val - prev.val)
            prev = root 
            dfs(root.right) 
        dfs(root)
        return res 