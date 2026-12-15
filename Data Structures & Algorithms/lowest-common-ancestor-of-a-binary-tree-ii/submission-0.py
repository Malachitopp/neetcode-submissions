# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or not p or not q:
            return None 

        parent = {root:None}
        q2 = deque([root]) 
        while q2:
            node = q2.popleft() 
            if node.left:
                parent[node.left] = node
                q2.append(node.left)
            if node.right:
                parent[node.right] = node
                q2.append(node.right)

        if q not in parent or p not in parent:
            return 
        
        children = set()
        cur = p 
        while cur:
            children.add(cur) 
            cur = parent[cur] 

        cur = q 
        while cur not in children:
            children.add(cur) 
            cur = parent[cur] 

        return cur 


