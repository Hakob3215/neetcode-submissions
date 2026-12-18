# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # basic O(N) is reverse list, remove Nth, reverse again
        h = reverse(head)
        p = h
        prev = None
        for i in range(n-1):
            prev = p
            p = p.next
        if prev:
            prev.next = p.next
            del p
        else:
            h = p.next
            del p
        return reverse(h)

def reverse(head: Optional[ListNode]) -> Optional[ListNode]:
    h = head
    prev = None
    while h:
        t = h.next
        h.next = prev
        prev = h
        h = t
    return prev