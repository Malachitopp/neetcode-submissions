# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        
        n = len(pairs) 

        if n <= 1:
            return pairs

        firstHalf = pairs[:n // 2 ]
        secondHalf = pairs[n // 2:] 


        left = self.mergeSort(firstHalf)
        right = self.mergeSort(secondHalf)

        return self.merge2arrays( left, right ) 


    
    def merge2arrays(self, array1, array2):
        output = [] 
        i, j = 0 , 0
        while i < len(array1) and j < len(array2):
            if array1[i].key <= array2[j].key:
                output.append(array1[i])
                i += 1
            elif array1[i].key > array2[j].key:
                output.append(array2[j])
                j += 1

        while i < len(array1):
            output.append(array1[i])
            i += 1
        while j < len(array2):
            output.append(array2[j])
            j += 1

        return output 