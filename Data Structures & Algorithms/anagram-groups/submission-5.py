class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        sameKey = defaultdict(list) 

        for word in strs:
            key = "".join(sorted(word)) 
            sameKey[key].append(word) 

        return [value for value in sameKey.values()]