class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # sliding window
        # data structure dict with set counts?
        # left and right, in between:
        # Char : Count --- compared to t dict Char : Count 
        # if all char in t has char in dict with count >= t count
        # track min length with right - left
        # when to adjust left and right?
        # if count of s[left] > t count, we can remove and left += 1
        # if fail we right += 1 and increment count of s[right]
        # so string only shrinks when we've seen another copy that accounts for it. 

        # count of letters in t
        count_t = defaultdict(int)
        # count of letters in substring
        count_s = defaultdict(int)
        # max tracker
        mini = float(math.inf)
        best = ()
        # O(m)
        for c in t:
            count_t[c] += 1

        have = 0
        need = len(set(t))


        left = 0
        for right in range(len(s)):
            count_s[s[right]] += 1 # add right char to set
            if count_s[s[right]] == count_t[s[right]]:
                have += 1
            while left != right and count_s[s[left]] > count_t[s[left]]:
                count_s[s[left]] -= 1
                if count_s[s[left]] == 0:
                    del count_s[s[left]]
                left += 1
            if have == need:
                length = right - left
                if right - left < mini:
                    mini = right-left
                    best = (left, right+1)
        if mini == float(math.inf):
            return ""
        return s[best[0]:best[1]]
def isSubset(dict_s: dict, dict_t: dict):
    for k,v in dict_t.items():
        if dict_s[k] < v:
            if dict_s[k] == 0:
                del dict_s[k]
            return False

    return True

            

