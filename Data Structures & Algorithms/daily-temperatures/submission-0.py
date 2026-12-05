class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures) 
        #stack holds temps in mono increasing order 
        stack = [] 

        for i, temp in enumerate(temperatures):

           
            while stack and stack[-1][0] < temp:
                stackTemp, stackIndex = stack.pop()
                result[stackIndex] = i - stackIndex 

            stack.append((temp,i)) 






        return result 