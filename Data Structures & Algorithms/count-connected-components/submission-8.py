class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        output = 0
        seen = set() 
        adj = {c:[] for c in range(n)} 

        for pre, nei in edges:
            adj[pre].append(nei) 
            adj[nei].append(pre) 

        def dfs(node):
            if node in seen:
                return 
            seen.add(node)
            
            for nei in adj[node]:
                dfs(nei)
        
        for i in range(n):
            if i not in seen:
                output += 1 
                dfs(i)


        return output