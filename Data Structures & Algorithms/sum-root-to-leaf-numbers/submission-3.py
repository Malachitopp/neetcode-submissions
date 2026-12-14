# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        
        current = "" 

        def pathSum(root, current):
            if not root:
                return '0'
            
            value = str(root.val) 
            current += value  
            left = pathSum(root.left, current) 
            right = pathSum(root.right, current)

            if not root.left and not root.right:
                return current
            
            return str(int(left) + int(right)) 
        return int(pathSum(root, ""))
