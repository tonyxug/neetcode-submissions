import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numDict = defaultdict(lambda: 0)
        for n in nums:
            numDict[n] += 1
        heap = [(cnt, num) for num, cnt in numDict.items()]
        return [num for cnt, num in heapq.nlargest(k, heap)]

        