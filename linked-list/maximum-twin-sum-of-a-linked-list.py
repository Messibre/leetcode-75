def pairSum(self, head: ListNode | None) -> int:
        tolist = []
        current = head
        while current:
            tolist.append(current.val)
            current = current.next

        max_sum = 0
        left = 0
        right = len(tolist) - 1
        while left < right:
            twin_sum = tolist[left] + tolist[right]
            max_sum = max(max_sum, twin_sum)
            left += 1
            right -= 1
        return max_sum
