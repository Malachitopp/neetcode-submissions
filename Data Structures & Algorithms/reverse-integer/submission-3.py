class Solution:
    def reverse(self, x: int) -> int:
        def outOfRange(x:int) -> bool: 
            if abs( x /-2**31  ) > 1:
                return True 
            else:
                return False 


        negative:bool = False 
        if x < 0:
            negative = True 

        x = abs(x)

        output = []

        while x // 10 != 0: 
            firstDigit = x % 10
            truncation = x // 10 
            output.append( firstDigit )
            x = truncation

        output.append(x)
        string = "" 
        for num in output:
            string += str(num)
        print(output) 
        num = int(string) if not negative else -1 * int(string) 

        return num if not outOfRange(num) else 0



            