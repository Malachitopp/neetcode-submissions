# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, maxSeen):
            # An empty subtree has no good nodes
            if not node:
                return 0

            # This node's own contribution: 1 if good, 0 if not
            good = 1 if node.val >= maxSeen else 0

            maxSeen = max(maxSeen, node.val)
            left = dfs(node.left, maxSeen)     # good nodes in the left subtree
            right = dfs(node.right, maxSeen)   # good nodes in the right subtree

            return good + left + right

        return dfs(root, root.val)