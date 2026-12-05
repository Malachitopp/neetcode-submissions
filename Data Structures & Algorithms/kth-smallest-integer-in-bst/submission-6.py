# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        current = k 
        output = root.val

        def dfs(node):
            nonlocal current, output 
            if not node:
                return   
            if current <= 0:
                return
            dfs(node.left)
            current -= 1 
            if current == 0:
                output = node.val
            dfs(node.right)
            return
        
        dfs(root)


        return output 