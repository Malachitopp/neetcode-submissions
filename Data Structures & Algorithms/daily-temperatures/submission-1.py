class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures) 

        stack = []
        for i, temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                resIndex = stack[-1][1]
                days = i - resIndex
                res[resIndex] = days 
                stack.pop() 
                
            stack.append((temp, i)) 

        return res 
