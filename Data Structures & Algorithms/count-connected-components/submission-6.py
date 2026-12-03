class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {c:[] for c in range(n)} 
        for pre, nei in edges:
            adj[pre].append(nei)
            adj[nei].append(pre)
        
        seen = set()
   
        def dfs( node ): 
            seen.add(node)
            for nei in adj[node]:
                if nei not in seen: 
                    dfs(nei)


        output = 0 
        for node in range(n):
            if node not in seen :
                dfs(node)
                output += 1 
            
        return output