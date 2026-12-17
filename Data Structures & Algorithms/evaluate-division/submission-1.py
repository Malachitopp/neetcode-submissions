class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list) 
        for equation, value in zip(equations, values):
            adj[equation[0]].append((equation[1],value))
            adj[equation[1]].append((equation[0], 1/value))

        def dfs(node, target, set):
            if node == target:
                return 1 
            if node in set:
                return -1 
            set.add(node)
            for nei, weight in adj[node]:
                if nei in set or nei == node:
                    continue 
                result = dfs(nei, target, set)
                if result != -1:
                    return result * weight 
            return -1 

        output = []
        for c, d in queries:
            if c not in adj or d not in adj:
                output.append(-1.0)            # unknown variable
            else:
                output.append(dfs(c, d, set()))
        return output

