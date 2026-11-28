class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        zeros = 0
        idx = -1
        for i, num in enumerate(nums):
            if num == 0:
                zeros += 1
                idx = i
        if zeros > 1:
            return [0] * n
        if zeros == 1:
            return [0] * idx + [self.product(idx, nums)] + [0] * (n - idx - 1)
        
        res = [self.product(0, nums)]
        for i in range(1, n):
            res.append(res[i - 1] // nums[i] * nums[i - 1])
        return res

    def product(self, exclude: int, nums: List[int]) -> int:
        res = 1
        for i in range(len(nums)):
            if i != exclude:
                res *= nums[i]
        return res