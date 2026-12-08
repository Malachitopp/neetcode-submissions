class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = {c : [] for c in range(len(edges)+1)}

        for node, nei in edges:
            adj[node].append(nei) 
            adj[nei].append(node) 

        completed = set() 
        cycle = set() 
        bad = [] 
        cycleNodes =set() 

        def dfs(node, parent):
            if node in cycle:
                cycleNodes.update(bad[bad.index(node):])
                return False 
            if node in completed:
                return True 
            
            cycle.add(node)
            bad.append(node) 
            for nei in adj[node]:
                if nei == parent:
                    continue 
                if not dfs(nei, node):
                    return False 
            
            completed.add(node) 
            cycle.remove(node) 
            bad.pop() 
            return True 
        dfs(1, None) 
        for x, y in reversed(edges):
            if x in cycleNodes and y in cycleNodes:
                return [x,y]

        

        