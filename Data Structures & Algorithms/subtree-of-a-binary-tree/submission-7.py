# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        if not root:
            return False
        if not subRoot:
            return False
        def sameTree(p, q):
            if not q and not p:
                return True 
            if not q or not p:
                return False 
            if q.val != p.val:
                return False 
            return sameTree(p.left, q.left) and sameTree(p.right, q.right) 

        return sameTree(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)