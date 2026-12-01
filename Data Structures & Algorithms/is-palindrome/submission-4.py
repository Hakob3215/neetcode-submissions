class Solution:
    def isPalindrome(self, s: str) -> bool:
        t = ""
        for c in s:
            if c.isalpha() or c.isdigit():
                t = t + c.lower()
        for i in range(len(t)):
            if t[i] != t[len(t)-1 - i]:
                return False
        return True