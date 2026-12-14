class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        good = set(s) 

        intervals = [] 

        def mergeIntervals(lists):
            lists.sort() 
            stack = [lists[0]]
            for i in range(1, len(lists)):
                if stack[-1][1] > lists[i][0] and stack[-1][1] < lists[i][1]:
                    stack[-1][1] = lists[i][1] 
                elif stack[-1][1] < lists[i][0]:
                    stack.append(lists[i])
            
            return stack

        for target in good:
            l, r = 0, len(s) -1
            while s[l] != target:
                l += 1 
            while s[r] != target:
                r -= 1 
            
            intervals.append([l, r]) 
    
        merged = mergeIntervals(intervals) 
        output = [] 
        for start, end in merged:
            output.append(end-start + 1)

        return output



         
