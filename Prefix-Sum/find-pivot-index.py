def pivotIndex(self, nums: list[int]) -> int:
        prefix=0
        total=sum(nums)
        suffix=0
        for i in range(len(nums)):
            suffix= total- prefix - nums[i]
            if prefix == suffix:
                    return i
            prefix=prefix + nums[i]                        
        return -1
