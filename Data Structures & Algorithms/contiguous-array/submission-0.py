class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        # as many zeros as ones 
        # length of the array // 2 

        prefix = {0:-1} # index 
        #number of ones in pj - pi 

        oneCounter = 0 
        zeroCounter = 0 
        res = 0
        maxSeen = 0 
        for i, num in enumerate(nums):
            if num == 1:
                oneCounter += 1 
            elif num == 0:
                zeroCounter += 1 

            if oneCounter - zeroCounter in prefix:
                maxSeen = max(maxSeen,i- prefix[oneCounter - zeroCounter] )
            else:
                prefix[oneCounter - zeroCounter] = i

        return maxSeen 
