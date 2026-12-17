# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        mapping = {i: chr(ord('a') + i) for i in range(26)}
        res = None

        q = deque([(root, '')])
        while q:
            node, current = q.popleft() 
            current = mapping[node.val] + current 
            if not node.left and not node.right:
                res = min(res, current) if res else current 
            if node.left:
                q.append((node.left, current))

            if node.right:
                q.append((node.right, current))

        return res
