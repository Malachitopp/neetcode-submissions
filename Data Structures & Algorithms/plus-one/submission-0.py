class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        output = [] 
        
        k = 1
        carry = 0 
        i = len(digits) - 1
        toAdd: bool = True 
        while k or carry:
            digit = digits[i] if i >= 0 else 0
            toAdd = k % 10
            value = toAdd  + digit + carry 
            carry = value // 10 
            value = value % 10
            toAdd = False 

            if i >= 0:
                digits[i] = value 
            else:
                digits = [value] + digits 
            k = k // 10 
            i -= 1 
        
        return digits 