def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix=1
        suffix=1
        result=[1]*len(nums)
        for i in range(len(nums)):
            result[i]=prefix
            prefix=nums[i]*prefix
        for j in range(len(nums)-1,-1,-1):
            result[j]*=suffix
            suffix=nums[j]*suffix
        return result
