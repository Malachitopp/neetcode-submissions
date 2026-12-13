class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        left, right, top, bottom = 0, len(matrix[0]) - 1, 0, len(matrix) - 1

        output = []
        while left <= right and top <= bottom:
            # walk left to right at the top 
            for i in range(left, right + 1):
                output.append(matrix[top][i])
            top += 1 # we need to move top down one layer since we have already searched the original top 

            # WALK top to bototm right 
            for i in range(top, bottom + 1):
                output.append(matrix[i][right])
            right -= 1 # because we have finished the right side 
            
            if not (left <= right and top <= bottom):
                break 
            # walk bottom right to bottom left 
            for i in range(right, left - 1, -1):
                output.append(matrix[bottom][i])
            bottom -= 1 # we move up 

            #walk bottom left to middle 
            for i in range(bottom, top - 1, -1):
                output.append(matrix[i][left])

            left += 1
        return output
