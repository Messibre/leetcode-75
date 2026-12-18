def findMaxAverage(self, nums: list[int], k: int) -> float:
        current_sum = sum(nums[:k])
        max=current_sum
        for i in range(k,len(nums)):
            current_sum = current_sum + nums[i] - nums[i-k]
            if current_sum > max:
                max = current_sum
        return max/k
