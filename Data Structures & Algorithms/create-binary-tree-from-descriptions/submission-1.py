import sys
sys.setrecursionlimit(10**5)

class Solution:
    def createBinaryTree(self, descriptions: List[List[int]]) -> Optional[TreeNode]:

        children = {} 
        is_child = {}

        for parent, child, isleft in descriptions:
            if parent not in children:
                children[parent] = [None, None] 
            children[parent][0 if isleft else 1] = child
            is_child[child] = True 

        rootValue = next(p for p in children if p not in is_child)

        def dfs(node):
            if not node:
                return 
            newTree = TreeNode(node)
            left, right = children.get(node, (None,None) )
            newTree.left = dfs(left) 
            newTree.right = dfs(right)
            return newTree

        return dfs(rootValue)
            
