class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            if not self.isValid(s, left):
                left += 1
                continue
            if not self.isValid(s, right):
                right -= 1
                continue
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True

    
    def isValid(self, s: str, idx: int) -> bool:
        val = ord(s[idx].lower())
        return (val >= ord('a') and val <= ord('z')) or (val >= ord('0') and val <= ord('9'))
        