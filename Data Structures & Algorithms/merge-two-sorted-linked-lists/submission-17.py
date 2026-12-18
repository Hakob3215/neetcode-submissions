# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        h1 = list1
        h2 = list2
        if not h1:
            return list2
        elif not h2:
            return list1
        z = None
        if h1.val <= h2.val:
            t = h1.next
            z = h1
            h1.next = None
            h1 = t
        else:
            t = h2.next
            z = h2
            h2.next = None
            h2 = t
        while h1 or h2:
            if not h1:
                z.next = h2
                break
            elif not h2:
                z.next = h1
                break
            if h1.val <= h2.val:
                z.next = h1
                t = h1.next
                h1.next = None
                z = h1
                h1 = t
            else:
                z.next = h2
                t = h2.next
                h2.next = None
                z = h2
                h2 = t
        if list1.val <= list2.val:
            return list1
        else:
            return list2
