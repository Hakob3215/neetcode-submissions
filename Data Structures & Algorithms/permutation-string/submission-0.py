class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # sliding window of fixed size?
        # keep track with Counter
        if len(s1) > len(s2):
            return False
        base = Counter(s1)
        left = 0
        start = Counter(s2[left:len(s1)]) # starting set
        if base == start:
            return True
        for right in s2[len(s1):]:
            print(base, start)
            start[right] += 1
            start[s2[left]] -= 1
            left += 1
            if base == start:
                return True
        return False
