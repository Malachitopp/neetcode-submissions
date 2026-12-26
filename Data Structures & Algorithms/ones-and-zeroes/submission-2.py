class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:

        cache = {}        
        def dfs(i:int , ones: int, zeros:int ) -> int:
            if i >= len(strs):
                return 0 

            if (i, ones, zeros) in cache:
                return cache[(i, ones, zeros)]

            manyOnes = 0 
            manyZeros = 0 
            for ch in strs[i]:
                if ch == '1':
                    manyOnes += 1 
                else:
                    manyZeros += 1 

            ans = 0
            if ones + manyOnes <= n and zeros + manyZeros <= m:
                ans = max(dfs(i + 1, ones, zeros), 1 + dfs( i + 1, ones + manyOnes, zeros + manyZeros))

            cache[(i, ones, zeros)] = max(dfs( i + 1 , ones, zeros), ans)

            return cache[(i, ones, zeros)]
            

        return dfs( 0, 0, 0) 

            



            