class Solution:
    def visibleMountains(self, peaks: List[List[int]]) -> int:
        # should we store all of trhe y coordinates that are taken? 
        # store all of the x coordinates with their y coordinates. That is the limiting factor 

        sortedPeaks = sorted(peaks) 
        stack = [] 

        for x,y in sortedPeaks:
            l, r = x - y, x + y 
            if stack and stack[-1][0] == l and stack[-1][1] == r:
                stack[-1][2] = True 
                continue 
            while stack and l <= stack[-1][0]:
                stack.pop() 
            if not stack or r > stack[-1][1]:
                stack.append([l, r, False])

        return sum(1 for _,_, dup in stack if not dup)
