class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) == 0:
            if len(nums2) % 2:
                return nums2[len(nums2) // 2]
            else:
                return (nums2[len(nums2)//2 - 1] + nums2[len(nums2)//2]) / 2
        if len(nums2) == 0:
            if len(nums1) % 2:
                return nums1[len(nums1) // 2]
            else:
                return (nums1[len(nums1)//2 - 1] + nums1[len(nums1)//2]) / 2

        l1 = 0
        l2 = 0
        r1 = len(nums1) - 1
        r2 = len(nums2) - 1

        b = len(nums1) + len(nums2)
        even = not (b % 2)

        nl1 = -1
        nl2 = -1
        nr1 = -1
        nr2 = -1

        while l1 <= r1 and l2 <= r2:
            m1 = (l1 + r1) // 2
            m2 = (l2 + r2) // 2
            num1 = nums1[m1]
            num2 = nums2[m2]
            if num1 > num2:
                nl1 = max(nl1, m1 + m2 + 1)
                nr1 = max(nr1, len(nums1) - m1 - 1)
                nl2 = max(nl2, m2)
                nr2 = max(nr2, len(nums2) - m2 - 1 + len(nums1) - m1)
            elif num2 > num1:
                nl1 = max(nl1, m1)
                nr1 = max(nr1, len(nums1) - m1 - 1 + len(nums2) - m2)
                nl2 = max(nl2, m1 + m2 + 1)
                nr2 = max(nr2, len(nums2) - m2 - 1)
            else:
                nl1 = max(nl1, m1 + m2)
                nr1 = max(nr1, len(nums1) - m1 - 1 + len(nums2) - m2)
                nl2 = max(nl2, m2 + m1 + 1)
                nr2 = max(nr2, len(nums1) - m1 - 1 + len(nums2) - m2 - 1)

            if nl1 == nr1 == b // 2:
                return num1
            if nl2 == nr2 == b // 2:
                return num2

            if nl1 == b//2 and nr1 == (b//2)-1 and even:
                if m1 - 1 >= 0:
                    if num2 < num1:
                        return (max(nums1[m1-1], num2) + num1) / 2
                    else:
                        return (nums1[m1-1] + num1) / 2
                else:
                    return (num1 + num2) / 2

            if nl1 == (b//2)-1 and nr1 == (b//2) and even:
                if m1 + 1 < len(nums1):
                    if num2 > num1:
                        return (min(nums1[m1+1], num2) + num1) / 2
                    else:
                        return (nums1[m1+1] + num1) / 2
                else:
                    return (num1 + num2) / 2

            if nl2 == b//2 and nr2 == (b//2)-1 and even:
                if m2 - 1 >= 0:
                    if num1 < num2:
                        return (max(nums2[m2-1], num1) + num2) / 2
                    else:
                        return (nums2[m2-1] + num2) / 2
                else:
                    return (num1 + num2) / 2

            if nl2 == (b//2)-1 and nr2 == (b//2) and even:
                if m2 + 1 < len(nums2):
                    if num1 > num2:
                        return (min(nums2[m2+1], num1) + num2) / 2
                    else:
                        return (nums2[m2+1] + num2) / 2
                else:
                    return (num1 + num2) / 2

            if nl1 > b//2:
                r1 = m1 - 1
                nl1 = -1
                nr1 = -1
            elif nr1 > b//2:
                l1 = m1 + 1
                nl1 = -1
                nr1 = -1
            elif nl2 > b//2:
                r2 = m2 - 1
                nl2 = -1
                nr2 = -1
            elif nr2 > b//2:
                l2 = m2 + 1
                nl2 = -1
                nr2 = -1
            else:
                if m1 + m2 < b // 2:
                    if num1 < num2:
                        l1 = m1 + 1
                    else:
                        l2 = m2 + 1
                else:
                    if num1 > num2:
                        r1 = m1 - 1
                    else:
                        r2 = m2 - 1
                nl1 = nr1 = nl2 = nr2 = -1

        k = b // 2
        if l1 > r1:
            right_val = nums2[k - l1]
            if not even:
                return right_val
            left_val = max(
                nums1[l1 - 1] if l1 > 0 else float('-inf'),
                nums2[k - l1 - 1] if k - l1 > 0 else float('-inf'),
            )
            return (left_val + right_val) / 2
        else:
            right_val = nums1[k - l2]
            if not even:
                return right_val
            left_val = max(
                nums2[l2 - 1] if l2 > 0 else float('-inf'),
                nums1[k - l2 - 1] if k - l2 > 0 else float('-inf'),
            )
            return (left_val + right_val) / 2