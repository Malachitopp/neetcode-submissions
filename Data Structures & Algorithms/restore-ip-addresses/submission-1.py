class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
       
        current=[]
        output = [] 
        visited = set() 

        def dfs(i, dots):
            if i >= len(s) and dots == 4:
                output.append(".".join(current))
                return 
            if dots > 4:
                return 

            for j in range(i, len(s)):
                if i != j and s[i] == "0":
                    continue
                if int(s[i : j+1]) < 256:
                    current.append(s[i : j +1]) 
                    dfs(j + 1, dots + 1)
                    current.pop() 

        dfs(0, 0) 
        return output 