class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # backtrack, if i can place a queen in spot x, where can i not put a queen? put it in the next valid spot, and then carry on doing this. Then pop off the last queen and try a different one 
        
        col = set() 
        posDiag = set() 
        negDiag = set() 

        res =  []
        board: List[List[str]] = [["."] * n for i in range(n)]

        def backtrack(r: int) -> None:
            if r == n:
                copy = ["".join(row) for row in board] # if we are at the last row, then we want to join every position 
                res.append(copy) 
                return 

            for c in range(n):
                if c in col or (r + c) in posDiag or (r -c) in negDiag:
                    continue 
                
                col.add(c) 
                posDiag.add(r + c) 
                negDiag.add(r - c) 
                board[r][c] = "Q" 

                backtrack(r + 1) 

                col.remove(c) 
                posDiag.remove(r + c) 
                negDiag.remove(r - c) 
                board[r][c] = "." 

        
        backtrack(0) 
        return res 