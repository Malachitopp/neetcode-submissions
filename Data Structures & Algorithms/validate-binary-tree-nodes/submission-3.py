class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: List[int], rightChild: List[int]) -> bool:

        seenChildren = set() 
        for child in leftChild:
            if child != -1:
                if child in seenChildren:
                    return False 
                seenChildren.add(child) 
        
        for child in rightChild:
            if child != -1:
                if child in seenChildren:
                    return False
            seenChildren.add(child) 
        root = -1
        for i in range(n):
            if i not in seenChildren:
                root = i 
        
        if root == -1:
            return False 

        visited = set() 
        stack=[root]
        while stack:
            node = stack.pop() 
            if node in visited or node == -1:
                continue 
            visited.add(node) 
            stack.append(leftChild[node]) 
            stack.append(rightChild[node])

        return len(visited)==n
            
        