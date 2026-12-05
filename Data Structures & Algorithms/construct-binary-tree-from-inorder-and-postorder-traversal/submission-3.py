# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        if not inorder or not postorder:
            return 
        
        root = postorder[-1]
        newNode = TreeNode(root) 
        indexPivot = inorder.index(root) 

        newNode.left = self.buildTree(inorder[:indexPivot], postorder[:indexPivot ])
        newNode.right = self.buildTree(inorder[indexPivot+1:], postorder[indexPivot:-1])

        return newNode