class Solution:
    def maxDistance(self, arrays: List[List[int]]) -> int:
        maxMin = []

        for i in range(len(arrays)):
            maxOfArray = max(arrays[i])
            minOfArray = min(arrays[i]) 

            maxMin.append((minOfArray, maxOfArray))

        maxDiff = 0
        mini, maxi = maxMin[0]
        for j in range(1,len(arrays)):
            minj, maxj = maxMin[j] 
            maxDiff = max(maxDiff, abs(maxi - minj), abs(mini - maxj))
            mini = min(minj, mini)
            maxi = max(maxi, maxj) 

            
        return maxDiff 
