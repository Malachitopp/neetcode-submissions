class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # search the rows first 
        rowStart = 0 
        rowEnd = len(matrix)  -1 
        while rowStart < rowEnd:
            midRow = (rowStart + rowEnd) // 2
            if target > matrix[midRow][-1]:
                rowStart = midRow + 1 
            else:
                rowEnd = midRow
        
        correctRow = rowStart 

        colStart = 0 
        colEnd = len(matrix[0]) - 1
        while colStart < colEnd:
            midCol = (colStart + colEnd) // 2 
            if matrix[correctRow][midCol] < target:
                colStart = midCol +  1
            else:
                colEnd = midCol 

        return matrix[correctRow][colStart] == target 









    def binarySearch(self, array, target):
        l,r = 0, len(array) - 1
        while l < r:
            mid = (l + r) // 2
            if target > array[mid]:
                l = mid + 1
            else:
                r = mid 

        return l 