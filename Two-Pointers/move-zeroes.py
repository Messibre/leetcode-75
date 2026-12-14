def moveZeroes(self, nums: list[int]) -> None:
        last_i=0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[last_i]=nums[i]
                last_i += 1
        for i in range(last_i,len(nums)):
            nums[i]=0
        return nums
