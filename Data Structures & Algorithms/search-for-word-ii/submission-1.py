class Trie:
    def __init__(self):
        self.children = {} 
        self.word = ""


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        self.root = Trie()    
        for word in words:
            self.insert(word)
        
        directions = [[1,0], [-1,0], [0,1], [0, -1]]
        rows, cols = len(board), len(board[0])

        visited = set() 
        output = [] 

        def dfs(r,c, node):
            if node.word:
                output.append(node.word)
                node.word = None 

            visited.add((r,c))
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or (nr, nc) in visited or board[nr][nc] not in node.children:
                    continue 
                
                dfs(nr,nc,node.children[board[nr][nc]] )
            visited.remove((r,c))
            return 

        startingLetters: set[str] = set() 
        for word in words:
            startingLetters.add(word[0])

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in startingLetters:
                    dfs(r,c,self.root.children[board[r][c]]) 

        return output
                


            

    def insert(self, word):
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = Trie() 
            
            cur = cur.children[c]
        cur.word = word


