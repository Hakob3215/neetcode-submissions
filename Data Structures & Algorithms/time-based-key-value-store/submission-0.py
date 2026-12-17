class TimeMap:

    def __init__(self):
        self.dictionary = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dictionary[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        maxi = -1 # max timestamp less than timestamp
        ret = ""
        times = self.dictionary[key] # get list
        left = 0
        right = len(times) - 1
        while left <= right:
            middle = (left + right) // 2
            if times[middle][0] > timestamp:
                right = middle - 1
            else:
                if times[middle][0] > maxi:
                    maxi = times[middle][0]
                    ret = times[middle][1]
                left = middle + 1
        return ret
                
