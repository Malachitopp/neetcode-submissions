class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        def searchStart(target, array):
            l, r = 0, len(array) 
            while l < r:
                mid = (l + r) // 2
                if target >= array[mid]:
                    l = mid + 1 
                else:
                    r = mid 
            
            return l 
        def searchEnd(target, array):
            l, r = 0, len(array) 
            while l < r:
                mid = (l + r) // 2
                if target > array[mid]:
                    l = mid + 1
                else:
                    r = mid 

            return l 

        output = [] 
        start = [] 
        end = [] 
        for s, e in flowers:
            start.append(s) 
            end.append(e)
        start.sort() 
        end.sort() 

        for person in people:
            flowersBloomed = searchStart(person, start )
            flowersStopped = searchEnd(person, end) 
            difference = abs(flowersBloomed - flowersStopped) 
            output.append(difference)

        return output