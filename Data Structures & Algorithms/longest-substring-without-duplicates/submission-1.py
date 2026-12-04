class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0
        unique = set() # set of chars in current unique substr 
        l , r = 0, 0
        unique.add(s[0]) # add l and r first
        maxi = len(unique)
        while r < len(s)-1:
            
            if l == r:
                r += 1
                if s[r] in unique:
                    l += 1
                else:
                    unique.add(s[r])
            else:
                r += 1
                if s[r] in unique:
                    while s[l] != s[r]:
                        unique.remove(s[l])
                        l += 1
                    l += 1
                unique.add(s[r])
            maxi = max(maxi, len(unique))
        return maxi