from bisect import bisect_left

class MedianFinder:

    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        index = bisect_left(self.nums, num)
        self.nums.insert(index, num)

    def findMedian(self) -> float:
        if len(self.nums) % 2 == 0:
            l = (len(self.nums)-1) // 2
            r = l + 1
            return (self.nums[l] + self.nums[r]) / 2
        else:
            return self.nums[(len(self.nums)-1)//2]
        
        