class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        bottom = [0] * n #horizontal 
        bottom[-1] = 1 

        for i in range(m-1, -1, -1):
            for j in range( n - 1 , -1 , -1):
                if j < n - 1:
                    bottom[j] += bottom[j+1]
        
        return bottom[0] 