class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = [] 
        # stack should hold only invalid ones. When we come across an invalid parenthis we pop from the stack and remove it from the string ? 
        newString = "" 

        i = 0 

        while i < len(s):
            if s[i] == "(":
                stack.append((s[i], i) ) 
            elif stack and s[i] == ")" and stack[-1][0] == "(":
                stack.pop()
            elif s[i] == ")" :
                stack.append((s[i], i) )
            i += 1 

        print(stack) # this is correct 

        indices = set() 
        while stack:
            _, index = stack.pop() 
            indices.add(index) 
        for i, ch in enumerate(s):
            if i not in indices:
                newString += ch
        return newString

            
            