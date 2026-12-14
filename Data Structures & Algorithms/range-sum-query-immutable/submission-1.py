class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums
        self.prefix = {0:0}
        counter = 0 
        for i,num in enumerate(nums):
            counter += num
            self.prefix[i + 1] = counter



    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)