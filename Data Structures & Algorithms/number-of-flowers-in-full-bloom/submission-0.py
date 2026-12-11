class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        # Brute force. For each person, have a counter, and count the amount of times that people[j] is between flower[i][0] < person[j] < flower[i][1]. then append that to an index
        

        def binarySearch(arrival, array):
            l, r = 0, len(array)
            while l < r:
                mid = (l + r) // 2 
                if arrival > array[mid]:
                    l = mid + 1 
                else:
                    r = mid 
                
            return l 
        def binarySearchForStart(arrival, array):
            l, r = 0, len(array)
            while l < r:
                mid = (l + r) // 2 
                if arrival >= array[mid]:
                    l = mid + 1   
                else:
                    r = mid
                
            return l 
    
        # i think this will return the index thats closest to the arrival, but will return index of the number thats just below it instead of above it 

        start = []
        end = []
        for s, e in flowers: 
            start.append(s) 
            end.append(e)
        start.sort()
        end.sort() 

        output = [] 

        def startEnd(start, end):
            return start - end 
        for j, arrival in enumerate(people):
            beforeArrivalIndex = binarySearchForStart(arrival, start) # amount that starts before arrival 
            afterArrivalIndex = binarySearch(arrival, end)  # amount that ends before the arrival 
            theDifference = startEnd(beforeArrivalIndex, afterArrivalIndex)

            output.append(theDifference) 

        return output 
