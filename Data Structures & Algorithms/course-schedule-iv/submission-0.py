class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        answer = []

        adj = {c: [] for c in range(numCourses)}
        for x,y in prerequisites:
            adj[x].append(y) 

        pre = defaultdict(set) 

        
        def dfs(course):

            if course in pre:
                return pre[course]
            
            result = set() 
            for nei in adj[course]:
                result.add(nei) 
                result.update(dfs(nei)) 
            
            pre[course] = result 
            return pre[course]
        for i in range(numCourses):
            dfs(i)
            
        for course, p in (queries):
            if p in pre[course]:
                answer.append(True) 
            else:
                answer.append(False) 

        return answer  

