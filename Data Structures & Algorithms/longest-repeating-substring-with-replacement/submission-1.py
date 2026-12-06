class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = defaultdict(int)
        left = 0
        maxi = 0
        for right in s:
            d[right] += 1 # add 1 to new char count
            while(not verifycounts(d, k)):
                d[s[left]] -= 1
                left += 1
            maxi = max(maxi, sum(d.values()))
        return maxi


def verifycounts(d, k):
    # take highest count in d as primary
    # subtract sum(d.values()) - max(d.values()) from k
    # if < 0, fail and increment left
    # if > 0 succeed and return sum(d.values())
    maxi = max(d.values())
    if k - (sum(d.values()) - maxi) < 0:
        return False
    return True