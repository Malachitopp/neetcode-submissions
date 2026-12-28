class Solution:
    def killProcess(self, pid: List[int], ppid: List[int], kill: int) -> List[int]:
        adj = defaultdict(list)

        for pid, parent in zip(pid, ppid):
            adj[parent].append(pid) 
        # i think we then find 5 

        visited = set() 
        def dfs(node):
            visited.add(node) 

            for nei in adj[node]:
                if nei in visited:
                    continue 
                dfs(nei) 

        dfs(kill) 
        return [value for value in visited] 
