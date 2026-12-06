class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # window size of k
        # first find max and build priority queue?
        # as window slides, remove left and add right, and assign max[i] = top of priority queue
        result = []
        left = 0
        pq = []
        # initial PriorityQueue
        for i in range(k):
            heapq.heappush(pq, (-nums[i],i)) # push with element for easy removal
        for j in range(k, len(nums)+1):
            while pq and pq[0][1] < left:
                heapq.heappop(pq)
            result.append(-pq[0][0])
            if j < len(nums):
                heapq.heappush(pq, (-nums[j], j))
            left += 1

        return result