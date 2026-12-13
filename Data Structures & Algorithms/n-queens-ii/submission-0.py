class Solution:
    def totalNQueens(self, n: int) -> int:
        columns: set[int] = set() 
        posDiag: set[int] = set() 
        negDiag: set[int] = set() 

        #board = [["."] for _ in range(n)]

        output = 0 
        def dfs(r):
            nonlocal output 

            if r == n:
                output += 1 
                return 
            for c in range(n):
                if c in columns or (r + c) in posDiag or (r - c) in negDiag:
                    continue 
                columns.add(c) 
                posDiag.add((r +c)) 
                negDiag.add((r -c))

                dfs(r + 1) 

                columns.remove(c)
                posDiag.remove((r + c)) 
                negDiag.remove((r -c)) 

        dfs(0)
        return output 




        