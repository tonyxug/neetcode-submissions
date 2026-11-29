from bisect import bisect_left

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # for i in range(0, len(numbers) - 1):
        #     idx = bisect_left(numbers, target - numbers[i], i + 1, len(numbers))
        #     if idx < len(numbers) and numbers[idx] == target - numbers[i]:
        #         return [i + 1, idx + 1]
        # return [0, 0]
        left, right = 0, len(numbers) - 1
        while left < right:
            total = numbers[left] + numbers[right]
            if total < target:
                left += 1
            elif total > target:
                right -= 1
            else:
                return [left + 1, right + 1]
        return [0, 0]
        