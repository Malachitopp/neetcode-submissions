class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []

        q = deque() 

        r, l = 0 , 0 
        while r < len(nums):
            while q and nums[r] > nums[q[-1]]:
                q.pop() 
            
            q.append(r) 

            while q[0] < l:
                q.popleft() 

            if r + 1 >= k:
                output.append(nums[q[0]])
                l += 1 
            r += 1  

        return output 