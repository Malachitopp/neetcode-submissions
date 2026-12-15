"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        if not p or not q:
            return 
        
        def createParentLink(ancestors, start):
            queue = deque([start])
            while queue:
                node = queue.popleft()
                ancestors[node] = node.parent   # root gets None here
                if node.parent:
                    queue.append(node.parent)


        qAncestors = {}
        createParentLink(qAncestors, q) 
        pAncestors = {}
        createParentLink(pAncestors, p ) 

        commonAncestors = set() 
        cur = q
        while cur:
            commonAncestors.add(cur) 
            cur = qAncestors[cur] 
        
        cur = p 
        while cur not in commonAncestors:
            cur = pAncestors[cur]

        return cur 

