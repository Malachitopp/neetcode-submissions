class TrieNode:
    def __init__(self):
        self.children = {} 
        self.word = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode() 

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode() # create a node for each child
            cur = cur.children[c] # move down to the next node 
        cur.word = True 


    def search(self, word: str) -> bool:
        # dfs through each letter of the word and return a boolean whether each letter is a node 
        def dfs(j, root):
            cur = root

            for i in range(j, len(word)):
                c = word[i]
                if c == ".":
                    for child in cur.children.values():
                        if dfs(i+1, child):
                            return True 
                    return False 

                else:
                    if c not in cur.children:
                        return False 
                    cur = cur.children[c]
            return cur.word
        
        return dfs(0,self.root)
