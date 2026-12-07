class TrieNode:
    def __init__(self):
        self.children = {} 
        self.sentences = defaultdict(int)

    
class AutocompleteSystem:

    def __init__(self, sentences: List[str], times: List[int]):
        self.root = TrieNode() 

        for s, t in zip(sentences, times):
            self.add_to_trie(s,t) 
        self.curr_node = self.root 
        self.dead = TrieNode() 
        self.curr_sentence = [] 

    def input(self, c: str) -> List[str]:
        if c == "#":#input ended so add it to the trie 
            curr_sentence = "".join(self.curr_sentence) # joins it together so it can be added as a string 
            self.add_to_trie(curr_sentence, 1) #first instance of the array 
            self.curr_sentence = [] # reset the current sentence and then point the current node at the root to reset it 
            self.curr_node = self.root 
            return []
        self.curr_sentence.append(c) # if the input carries on, then we can add to the current sentence 
        if c not in self.curr_node.children:
            self.curr_node = self.dead 
            return [] #the next character hasnt been seen before 
        self.curr_node = self.curr_node.children[c] # move the node forward to the next 
        items = [(val, key) for key, val in self.curr_node.sentences.items()]
        heapq.heapify(items)
        k = 3 
        ans = [] 
        while k > 0 and items:
            ans.append(heapq.heappop(items))
            k -= 1         
        return [item[1] for item in ans]




    
    def add_to_trie(self, sentence, count):
        node = self.root
        for c in sentence:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c] 

            node.sentences[sentence] -= count 
        


# Your AutocompleteSystem object will be instantiated and called as such:
# obj = AutocompleteSystem(sentences, times)
# param_1 = obj.input(c)