class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {c:[] for c in range(numCourses)}
        for pre, nei in prerequisites:
            adj[pre].append(nei) 

        visited = set() 
        cycle = set() 
        output = []

        def dfs(course):
            if course in cycle:
                return False 
            if course in visited:
                return True 
            cycle.add(course) 

            for nei in adj[course]:
                if not dfs(nei):
                    return False 
            
            visited.add(course) 
            cycle.remove(course)
            output.append(course)
            return True
        
        for course in range(numCourses):
            if not (dfs(course)):
                return []
        
        return output