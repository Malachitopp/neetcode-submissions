class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:

        i = len(num) - 1
        carry = 0 
        while k or carry :
            digit = num[i] if i >= 0 else 0
            toAdd = k % 10  
            value = digit + toAdd + carry
            carry = value // 10
            value = value % 10 
            if i >= 0:
                num[i] = value 
            else:
                num = [value] + num 
            k = k // 10 
            i -= 1 
           

        return num 


