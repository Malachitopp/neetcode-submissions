class Solution:
    def hammingWeight(self, n: int) -> int:
        output = 0

        for i in range(32):
            pos = (n >> i) & 1 #shift everything by i places and & 1. This will turn the ith bit to 0 or 1, and every other 1 in the bits to 0 
            output +=  pos 

        return output