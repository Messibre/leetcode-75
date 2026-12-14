def moveZeroes(self, nums: list[int]) -> None:
        last_i=0
        count=0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[last_i]=nums[i]
                last_i += 1
            else:
                count+=1
        k= len(nums)-count
        for i in range(k,len(nums)):
            nums[i]=0
        return nums
