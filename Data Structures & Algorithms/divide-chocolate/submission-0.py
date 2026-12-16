class Solution:
    def maximizeSweetness(self, sweetness: List[int], k: int) -> int:
        total = sum(sweetness) 
        lowerBound = min(sweetness) 
        upperBound = total // (k + 1) 


        while lowerBound < upperBound:
            mid = (lowerBound + upperBound + 1) // 2
            curSweetness = 0 
            allocatedChocolate = 0 

            for s in sweetness:
                curSweetness += s 
                if curSweetness >= mid: # allocate atleast mid. When we have, then 1 more person has atleast mid chocolate 
                    allocatedChocolate += 1 
                    curSweetness = 0 

            if allocatedChocolate >= k + 1:
                lowerBound = mid 
            else:
                upperBound = mid - 1 
            
            
        return upperBound 
