class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sortedNums = sorted(nums)
        res = []
        for i in range(0, len(sortedNums) - 2):
            if i != 0 and sortedNums[i] == sortedNums[i - 1]:
                continue
            twoRes = self.twoSum(-sortedNums[i], sortedNums, i + 1)
            for v in twoRes:
                res.append([sortedNums[i]] + v)
        return res

    def twoSum(self, target: int, nums: list[int], left: int) -> list[list[int]]:
        res = []
        right = len(nums) - 1
        while left < right:
            if right != len(nums) - 1 and nums[right] == nums[right + 1]:
                right -= 1
                continue
            if nums[left] + nums[right] < target:
                left += 1
            elif nums[left] + nums[right] > target:
                right -= 1
            else:
                res.append([nums[left], nums[right]])
                left += 1
                right -= 1
        return res
        