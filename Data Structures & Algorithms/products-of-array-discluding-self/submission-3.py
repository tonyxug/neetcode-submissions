class Solution:
    # def productExceptSelf(self, nums: List[int]) -> List[int]:
    #     n = len(nums)
    #     left = [1] * n
    #     right = [1] * n
    #     for i in range(1, n):
    #         left[i] = left[i - 1] * nums[i - 1]
    #         right[n - 1 - i] = right[n - i] * nums[n - i]
    #     res = [0] * n
    #     for i in range(n):
    #         res[i] = left[i] * right[i]
    #     return res

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n
        for i in range(1, n):
            res[i] = res[i - 1] * nums[i - 1]
        
        postfix = 1
        for i in range(n - 2, -1, -1):
            postfix *= nums[i + 1]
            res[i] *= postfix

        return res