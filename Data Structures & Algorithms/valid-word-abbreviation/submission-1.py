class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        # len word = the sum of the characters plus the sum of the abbreviations ? 
        # they should equal 

        target: int = len(word) 

        runningSum: int = 0 
        previousCharacter = "" 
        i = 0 
        j = 0 
        while i < len(abbr) and j < len(word):
            
            if abbr[i].isdigit():
                r = i 
                while r < len(abbr) and abbr[r].isdigit():
                    r += 1 
                number = abbr[i: r] 
                if number[0] == "0":
                    return False 
                runningSum += int(number) 
                i = r 
                j += int(number)
                continue 
            else:
                if j >= len(word) or word[j] != abbr[i]:
                        return False
                i += 1
                j += 1

        return i == len(abbr) and j == len(word)
