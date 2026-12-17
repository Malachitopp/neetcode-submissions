class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]):
        adj = defaultdict(list) 
        for start, end in prerequisites:
            adj[start].append(end) 

        cycle = set() 
        visited =set() 
        def dfs(course):
            if course in cycle:
                return False 
            if course in visited:
                return True 
            cycle.add(course) 
            for nei in adj[course]:
                if not dfs(nei):
                    return False 
            cycle.remove(course)
            visited.add(course)
            return True 

        for i in range(numCourses):
            if not dfs(i):
                return False 
        return True 

