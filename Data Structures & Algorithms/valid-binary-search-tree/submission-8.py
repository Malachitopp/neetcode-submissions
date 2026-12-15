# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        # compare the next node with the parent 
        # we need to keep track of parent 

        if not root:
            return True 
        
        q = deque([(root, -float('inf'), float('inf'))]) # root, smallest, largest 

        while q:
            node, smallest, largest = q.popleft() 
            if not smallest < node.val < largest:
                return False 

            if node.left:
                q.append((node.left, smallest, node.val))
            if node.right:
                q.append((node.right, node.val, largest))

        return True 