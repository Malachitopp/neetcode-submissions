class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""  
        for word in strs:
            length = len(word)
            output += f"{length}#{word}"
        return output

    def decode(self, s: str) -> List[str]:
        i = 0 
        output = []

        while i < len(s):
            j = i 
            while s[j] != '#':
                j += 1 
            
            length = s[i:j]
            i = j + int(length)
            word = s[j+1 : i + 1 ]
            j = i + 1 
            i += 1 
            output.append(word) 

        return output