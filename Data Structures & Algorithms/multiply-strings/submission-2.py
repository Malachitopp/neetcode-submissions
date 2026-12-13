class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # bus method for multiplication 

        product = [0] * (len(num1) + len(num2))

        for i, n1 in enumerate(reversed(num1)):
            carry =  0 # for each row we have a new carry 
            for j, n2 in enumerate(reversed(num2)):
                value =  int(n2) * int(n1)

                product[i + j] += value 
                carry = product[i + j] // 10
                product[i  + j + 1] += carry 
                product[i + j] %= 10

        for i, num in enumerate(product):
            product[i] = str(num) 
        product.reverse()
        return ("".join(product)).lstrip('0') or "0"