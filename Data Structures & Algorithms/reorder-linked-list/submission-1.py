# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head.next:
            return
        if not head.next.next:
            return
        helper(head, head.next)

def helper(h: Optional[ListNode], t: Optional[ListNode]) -> Optional[ListNode]:
    # if t.next, call h, t.next
    if t.next:
        q = helper(h,t.next)
        if not q:
            return None
        if q is t:
            t.next = None
            return None
        if q.next is t:
            t.next = None
            return None
        p = q.next
        q.next = t
        t.next = p
        return p
    else: 
        # t.next is none so at end
        # rewiring
        p = h.next # temp to store next
        h.next = t
        t.next = p
        return p