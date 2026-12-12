class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        counter = 0 
        visited = set() 
        for i, ch in enumerate(s):
            if ch in visited:
                continue 
            visited.add(ch)

            last = i 

            for j in range(i, len(s)):
                if s[j] == ch:
                    last = j 
            count: int = len(set(s[i + 1: last]))
            counter += count 
        
        return counter