class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def validChange(word1: str, word2: str) -> bool:
            howManyDifferent = 0
            i, j = 0, 0 
            while i < len(word1)  and j < len(word2):
                if word1[i] != word2[j]:
                    howManyDifferent += 1
                
                i += 1
                j += 1 
            return  howManyDifferent == 1 
        # O(word) 

        # top down dp ? dfs will return the number of changes required to reach the word from position i 

        q: List[str, int] = deque()
        q.append((beginWord, 1)) 
        visited = set() 
        while q:
            currentWord, counter = q.popleft() 
            if currentWord == endWord:
                return counter
            for word in wordList:
                valid: bool = validChange(currentWord, word) 
                if valid and word not in visited:
                    visited.add(word) 
                    q.append((word, counter + 1)) 
                        

                

        return 0 