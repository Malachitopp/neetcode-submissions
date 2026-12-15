# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        parents = {root: None}

        def dfs(root):
            if not root:
                return 
            left = dfs(root.left) 
            if left:
                parents[root.left] = root 
            right = dfs(root.right) 
            if right:
                parents[root.right] = root 
            return root 
        stack = deque([root]) 
        while stack:
            node = stack.popleft() 
            if node.left:
                parents[node.left] = node
                stack.append(node.left) 
            if node.right:
                parents[node.right] = node
                stack.append(node.right) 

        
     
        if p not in parents or q not in parents:
            return 
            
        ancestors = set() 
        cur = p
        while cur:
            ancestors.add(cur) 
            cur = parents[cur] 
        cur = q
        while cur not in ancestors:
            ancestors.add(cur)
            cur = parents[cur]

        return cur 