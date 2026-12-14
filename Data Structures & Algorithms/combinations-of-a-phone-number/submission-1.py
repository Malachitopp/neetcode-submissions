class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return [] 
        current = []
        output = []

        numberToLetters: dict[int, str] = {1: "", 2: "abc", 3: "def", 4: "ghi", 5: "jkl", 6: "mno", 7: "pqrs", 8: "tuv", 9: "wxyz", 0:""} 

        def dfs(i):
            if i >= len(digits):
                output.append("".join(current)) 
                return 
            
            digit = int(digits[i])
            other = numberToLetters[digit] 

            for ch in other:
                current.append(ch) 
                dfs(i + 1) 
                current.pop() 

        dfs(0) 
        return output 

                