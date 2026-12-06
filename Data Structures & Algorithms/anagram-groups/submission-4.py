class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # sorted word : list of words that have the same sort
        res = defaultdict(list)

        for word in strs:
            sortedWord = "".join(sorted(word))
            res[sortedWord].append(word)
        return list(res.values())


         
       
