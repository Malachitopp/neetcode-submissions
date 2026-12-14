# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return "#"
        left = self.serialize(root.left) 
        right = self.serialize(root.right) 

        return str(root.val) + ',' + left + ',' + right 
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        value = data.split(',')
        q = deque(value)

        def build(q):
            value = q.popleft() 
            if value == "#":
                return None
            root = TreeNode(int(value)) 
            root.left = build(q)
            root.right = build(q) 

            return root 

        return build(q)
