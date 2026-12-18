class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        

        lut = {}

        for i, num in enumerate(nums):
            complement = target-num
            if complement in lut and lut[complement] != i:
                return [lut[complement], i]

            lut[num] = i 

        # for i, num in enumerate(nums):
        #     res = target - num

        #     if res in lut:
        #         return [i, lut[res]]