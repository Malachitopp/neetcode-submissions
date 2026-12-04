# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return [] 

        q = deque([root]) 
        output = []
        while q:
            currLevel = []
            for i in range(len(q)):
                node = q.popleft() 
                currLevel.append(node.val)
                if node.left:
                    #currLevel.append(node.left.val)
                    q.append(node.left)
                if node.right:
                    #currLevel.append(node.right.val) 
                    q.append(node.right)
            output.append(currLevel)
        
        return output
