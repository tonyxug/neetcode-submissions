class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        res = 0
        left = 0
        for i, c in enumerate(s):
            if c in seen and left <= seen[c]:
                res = max(res, i - left)
                left = seen[c] + 1
            seen[c] = i
        return max(res, len(s) - left)
        