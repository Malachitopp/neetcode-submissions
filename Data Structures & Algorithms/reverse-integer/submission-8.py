class Solution:
    def reverse(self, x: int) -> int:
        if x == 0:
            return 0

        isNegative: bool = True if x < 0 else False
    
        output = ""
        x = abs(x) 

        while x > 0:
            toMove: int = x % 10  # 1234 % 10 = 4 

            x = x // 10  # 1234 -> 123 
            output += str(toMove)  # [4, 3, 2, 1]

        number: int = int(output )

        number = -1 * number if isNegative else number 
        if not (-2**31 <= number <= 2**31 -1):
            return 0
        else:
            return number




