class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # binary search between 1 and max(piles)
        # b = middle
        # for each do sum([x mod b + 1 for x in piles])
        # if sum > h:
        # too slow, middle = left
        # if h > sum
        # fast enough, keep track of mini and 
        # right = middle 
        left = 1
        right = max(piles)
        mini = float(math.inf)
        count = 0
        while left <= right:
            count += 1
            middle = (left + right) // 2
            hours = sum([math.ceil(x / middle) for x in piles])
            print(left, right, middle, hours)
            if hours > h:
                left = middle + 1
            else:
                mini = min(mini, middle)
                right = middle - 1
            
        return  mini