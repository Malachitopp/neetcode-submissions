class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] 

        maxSeen = 0
        for i, bar in enumerate(heights):
            start = i # the index of the smallest possible bar 
            while stack and stack[-1][0] >=  bar:
                height, index = stack.pop() 
                maxSeen = max(maxSeen, height * (i - index)) 
                start = index 
            
            stack.append((bar, start)) 

        for height, index in stack:
            maxSeen = max(maxSeen, height * (len(heights) - index)) 
        
        return maxSeen 

