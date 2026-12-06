# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        n = len(pairs) 
        split = n // 2
        if n <= 1:
            return pairs

        firstHalf = pairs[:split]
        secondHalf = pairs[split: ] 

        left = self.mergeSort(firstHalf)
        right = self.mergeSort(secondHalf)

        return self.merge(left, right)

    
    def merge(self, a, b) -> List:
        output = [] 

        i, j = 0, 0

        while i < len(a) and j < len(b):
            if a[i].key <= b[j].key:
                output.append(a[i])
                i += 1 
            else:
                output.append(b[j])
                j += 1 

        while i < len(a):
            output.append(a[i])
            i += 1 
        while j < len(b):
            output.append(b[j])
            j += 1 
        return output  