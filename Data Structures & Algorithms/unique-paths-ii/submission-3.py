class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows, cols = len(obstacleGrid), len(obstacleGrid[0])
        bottomRow = [0] * cols 
        bottomRow[-1] = 1 


        for r in range(rows - 1, -1 ,-1 ):
            for c in range(cols - 1, -1, -1):
                if obstacleGrid[r][c] == 1:
                    bottomRow[c] = 0 
                elif c < cols - 1:
                    bottomRow[c] = bottomRow[c] + bottomRow[c + 1] 
        return bottomRow[0] 
            
                

