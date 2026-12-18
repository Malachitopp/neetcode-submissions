class Solution:
    def solveSudoku(self, grid: List[List[str]]) -> None:
        # we must fill in empty spaces, so we need to make an emptyt array 
        empty = []
        rows = defaultdict(set) 
        cols = defaultdict(set) 
        squares = defaultdict(set)  

        R, C = 9, 9 
        for r in range(R):
            for c in range(C):
                if grid[r][c] == '.':
                    empty.append((r,c))
                else:
                    ch = grid[r][c] 
                    rows[r].add(ch) 
                    cols[c].add(ch) 
                    squares[(r //3, c // 3)].add(ch)


                    
        def dfs(i):
            if i >= len(empty):
                return True
            
            r, c = empty[i] 
            for ch in '123456789':
                if ch in rows[r] or ch in cols[c] or ch in squares[(r //3, c //3)]:
                    continue 
                cols[c].add(ch) 
                rows[r].add(ch) 
                squares[(r // 3, c //3)].add(ch) 

                grid[r][c] = ch 
                if dfs(i + 1) :
                    return True # we dont change the grid now, its done  
                grid[r][c] = '.' 
                cols[c].remove(ch) 
                rows[r].remove(ch) 
                squares[(r//3, c//3)].remove(ch) 

            return False  # grid wasnt complete 

        dfs(0)
