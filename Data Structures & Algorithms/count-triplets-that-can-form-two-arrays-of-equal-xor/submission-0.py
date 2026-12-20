class Solution:
    def countTriplets(self, arr: List[int]) -> int:
        output = 0 

        for i, start in enumerate(arr):
            cur = start 
            for k in range(i + 1, len(arr)):
                # if i and k xorr then add k - i 
                if cur ^ arr[k] == 0:
                    output += k - i 
                cur ^= arr[k]

        return output 
