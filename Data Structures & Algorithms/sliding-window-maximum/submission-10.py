class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l, r = 0, k - 1

        output = []

        # CHANGED: seed with the first k-1 elements, not just the max of the first k
        maxHeap = [(-nums[i], i) for i in range(k - 1)]
        heapq.heapify(maxHeap)

        while r < len(nums):

            # CHANGED: > k  ->  >= k
            while maxHeap and (-maxHeap[0][0] < nums[r] or r - maxHeap[0][1] >= k):
                heapq.heappop(maxHeap)

            heapq.heappush(maxHeap, (-nums[r], r))

            output.append(-maxHeap[0][0])
            r += 1
            l += 1

        return output