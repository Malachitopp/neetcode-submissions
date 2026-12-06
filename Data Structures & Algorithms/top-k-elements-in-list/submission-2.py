class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {} 
        output = []
        freq = [ [] for i in range(len(nums) + 1 )]

        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1

        # array of ( count, number ) 
        sortedArray = sorted(frequency.items(), key = lambda x: x[1], reverse = True)
        

        return [count for count, num in sortedArray[:k]]