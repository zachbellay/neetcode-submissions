from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counter = defaultdict(int)

        for num in nums:
            counter[num] += 1
        
        freqs = [[] for _ in range(len(nums) +1)]

        for num, count in counter.items():
            freqs[count].append(num)

        result = []
        for i in range(len(freqs)-1, -1, -1):
            while len(result) < k and len(freqs[i]) > 0:
                result.append(freqs[i].pop())

        return result