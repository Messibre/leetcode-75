def increasingTriplet(self, nums: list[int]) -> bool:
        first=float('inf')
        second=float('inf')
        for i in range(len(nums)):
            if first >= nums[i]:
                first = nums[i]
            elif second >= nums[i]:
                second = nums[i]
            else:
                return True
        return False
