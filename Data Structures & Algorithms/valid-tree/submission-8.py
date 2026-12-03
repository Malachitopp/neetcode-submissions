class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {c:[] for c in range(n)} 

        for node, nei in edges:
            adj[node].append(nei)
            adj[nei].append(node)

        cycle = set() 
        completed = set() 

        def dfs(node:List[int], parent) -> bool:
            if node in cycle:
                return False 
            if node in completed:
                return True 
            cycle.add(node) 
            for nei in adj[node]:
                if nei == parent:
                    continue 
                if not dfs(nei, node):
                    return False
            cycle.remove(node) 
            completed.add(node) 
            return True
       
        dfs(0, -1) 
        return len(completed) == n 