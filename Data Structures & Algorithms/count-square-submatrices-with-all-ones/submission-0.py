class Solution:
    def countSquares(self, matrix: List[List[int]]) -> int:
        #2x2 = 5 diff squares, 3x3 = 9 + 4 + 1 
        # i think the rule is n^2 + n-1^2 
        def subSquares(n):
            if n <= 0:
                return 0 
            return n**2 + subSquares(n-1) 

        rows, cols = len(matrix), len(matrix[0]) 
        directions = [[-1,0], [-1,-1],[0,-1]] 

        count = 0 
        # n x m 
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    continue 
                minSeen = float('inf')
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc 
                    if nr < 0 or nc < 0:
                        minSeen = 0 # out of bounds 
                    else:
                        minSeen = min(minSeen, matrix[nr][nc]) 
                    
                matrix[r][c] = minSeen + 1 
                count += matrix[r][c]

        return count 


# 1 1 1 
# 1 0 1
# 1 1 1

                
