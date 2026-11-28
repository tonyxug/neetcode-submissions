class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]
            right[n - 1 - i] = right[n - i] * nums[n - i]
        res = [0] * n
        for i in range(n):
            l = left[i] if i > 0 else 1
            r = right[i] if i < n - 1 else 1
            res[i] = l * r
        return res