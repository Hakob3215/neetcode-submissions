# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        dic = defaultdict(bool)
        h = head
        while h:
            if dic[h]:
                return True
            dic[h] = True
            h = h.next
        return False