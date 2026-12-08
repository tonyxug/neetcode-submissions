class Solution:
    # def characterReplacement(self, s: str, k: int) -> int:
    #     res = 0
    #     for c in set(s):
    #         l, r = 0, 0
    #         flip = 0
    #         while r < len(s):
    #             if s[r] == c:
    #                 r += 1
    #                 res = max(res, r - l)
    #             elif flip < k:
    #                 flip += 1
    #                 r += 1
    #                 res = max(res, r - l)
    #             elif s[l] == c:
    #                 l += 1
    #             else:
    #                 flip -= 1
    #                 l += 1
    #     return res

    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res = 0
        l = 0
        maxf = 0
        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1
            maxf = max(maxf, count[s[r]])
            while (r - l + 1) - maxf > k:
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)

        return res

        

        