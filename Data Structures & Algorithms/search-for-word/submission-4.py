class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        rows, cols = len(board) , len(board[0]) 

        visited = set() 
        current = [] 

        def dfs(r,c):
            current.append(board[r][c])

            if "".join(current) == word:
                return True 

            visited.add((r,c))
            for dr, dc in directions:
                nr ,nc = r + dr, c + dc 
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or (nr,nc) in visited or board[nr][nc] != word[len(current)]:
                    continue 
                
                if dfs(nr, nc):
                    return True 
                
            visited.remove((r,c)) 
            current.pop() 
            return False 
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r,c):
                        return True 
                    
        return False 
