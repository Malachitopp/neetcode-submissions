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
        dataSplit = data.split(",") 
        q = deque(dataSplit) 

        def build(q):
            root = q.popleft() 
            if root == "#":
                return None 
            
            rootNode = TreeNode(int(root))
            rootNode.left = build(q) 
            rootNode.right = build(q) 

            return rootNode

        return build(q) 
        

            
        