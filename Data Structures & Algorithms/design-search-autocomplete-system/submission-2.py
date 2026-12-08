class Trie:
    def __init__(self):
        self.children = {} 
        self.sentences = defaultdict(int ) 

class AutocompleteSystem:

    def __init__(self, sentences: List[str], times: List[int]):
        self.root = Trie()
        for s, t in zip(sentences, times):
            self.addTrie(s,t) # add the node 
        self.currSentence = []
        self.currNode = self.root 
        self.dead = Trie() 

    def input(self, c: str) -> List[str]:
        if c == "#":
            sentence = "".join(self.currSentence)
            self.addTrie(sentence, 1) 
            self.currSentence = []
            self.currNode = self.root 
            return [] 
        
        self.currSentence.append(c) 
        if c not in self.currNode.children:
            self.currNode = self.dead 
            return [] 
        self.currNode = self.currNode.children[c] 
        
        items = [(val, key) for key, val in self.currNode.sentences.items()]
        ans = [] 
        k = 3 
        heapq.heapify(items)
        while k > 0 and items:
            ans.append(heapq.heappop(items)) 
            k -= 1 
        return [item[1] for item in ans]

    
    def addTrie(self, sentence, count):
        cur = self.root
        for c in sentence:
            if c not in cur.children:
                cur.children[c] = Trie() 
            
            cur = cur.children[c] 
        
            cur.sentences[sentence] -= count 
        


# Your AutocompleteSystem object will be instantiated and called as such:
# obj = AutocompleteSystem(sentences, times)
# param_1 = obj.input(c)
