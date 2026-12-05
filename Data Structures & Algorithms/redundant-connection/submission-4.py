class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = {c:[] for c in range(len(edges)+1 )}
        for x, y in edges:
            adj[x].append(y) 
            adj[y].append(x) 
            
        cycle = set()
        completed = set()
        path = []            # new
        cycle_nodes = set()  # new

        def dfs(node, parent):
            if node in cycle:
                cycle_nodes.update(path[path.index(node):])  # new
                return False
            if node in completed:
                return True
            cycle.add(node)
            path.append(node)  # new

            for nei in adj[node]:
                if nei == parent:
                    continue
                if not dfs(nei, node):
                    return False
            cycle.remove(node)
            path.pop()  # new
            completed.add(node)

            return True

        dfs(1, None)

        for x, y in reversed(edges):
            if x in cycle_nodes and y in cycle_nodes:
                return [x, y]