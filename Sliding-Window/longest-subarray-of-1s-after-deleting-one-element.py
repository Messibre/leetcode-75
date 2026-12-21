def longestSubarray(self, nums: list[int]) -> int:
        front=0
        count_0=0
        maxi=0
        for i in range(len(nums)):
            if nums[i] == 0:
                count_0 += 1

            while count_0 > 1:
                if nums[front] == 0:
                    count_0 -= 1
                front += 1

            current_len = i - front + 1
            if current_len > maxi:
                maxi = current_len - 1
        return maxi
