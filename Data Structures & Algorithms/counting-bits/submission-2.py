class Solution:
    def countBits(self, n: int) -> List[int]:
        array = [0] * (n+1) 

        def helper(num):
            output = 0
            for i in range(32):
                xor = (num >> i) & 1
                output += xor 
            
            return output 

        for i in range(n+1):
            array[i] = helper(i)

        return array 