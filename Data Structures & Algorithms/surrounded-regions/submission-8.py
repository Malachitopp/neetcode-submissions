class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [[1,0],[-1,0],[0,1],[0,-1]] 
        rows, cols = len(board), len(board[0]) 

        def dfs(r,c):
            board[r][c] = "S"
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr >= rows or nc >= cols or nr < 0 or nc < 0 or board[nr][nc] == "X" or board[nr][nc] == "S":
                    continue 
                board[nr][nc] = "S" 

                dfs(nr,nc)
            

        for c in range(cols):
            if board[0][c] == "O":
                dfs(0, c) 
            if board[rows-1][c] == "O":
                dfs(rows-1, c) 
        for r in range(rows):
            if board[r][0] == "O":
                dfs(r, 0)
            if board[r][cols-1] == "O":
                dfs(r, cols - 1)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                if board[r][c] == "S":
                    board[r][c] = "O"