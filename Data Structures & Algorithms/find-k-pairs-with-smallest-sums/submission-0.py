class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        # different index 
        # minHeap(sum, i, j)? pop k times 
        
        minHeap = []
        output = [] 

        for i in range(min(len(nums1), k)):
            total = nums1[i] + nums2[0] 
            heapq.heappush(minHeap, (total, i, 0))

        while len(output) < k:
            total, i, j = heapq.heappop(minHeap) 
            output.append([nums1[i],nums2[j]]) 

            if j + 1 < len(nums2):
                heapq.heappush(minHeap, (nums1[i] + nums2[j+1], i, j + 1))

        return output

