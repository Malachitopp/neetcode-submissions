class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        # we want four equal subsets 
        
        if sum(matchsticks) % 4 != 0:
            return False 
        target = sum(matchsticks) // 4
        visited =set()
        
        def dfs(i, k, current): # the index, the number of groups left to get and the current sum

            if k == 0:
                return True 
            if current == target:
                return dfs(0, k - 1, 0) 
            
            for j in range(i, len(matchsticks)):
                if j in visited or current + matchsticks[j] > target:
                    continue 
                visited.add(j) 
                if dfs(j + 1, k, current + matchsticks[j]):
                    return True
                visited.remove(j)

            return False 
        
        return dfs(0, 4, 0)


