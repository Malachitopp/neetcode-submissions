class Solution:
    def isHappy(self, n: int) -> bool:
       
        seen = set() # set of completed squares 

        integer = str(n) 
        def dfs(num: str)->bool:
            if int(num) == 1:
                return True 

            if int(num) in seen:
                return False 
            seen.add(int(num)) 

            square = 0 
            for ch in num:
                square += int(ch)**2 

           
            return dfs(str(square))
        
        return dfs(integer) 



