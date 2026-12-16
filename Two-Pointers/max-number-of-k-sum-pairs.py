def maxOperations(self, nums: List[int], k: int) -> int:
        count=0
        dicti={}
        for i in range(len(nums)):
            if k-nums[i] in dicti and dicti[k-nums[i]] > 0:
                count+=1
                dicti[k-nums[i]]-=1
            else:
                dicti[nums[i]]= dicti.get(nums[i],0) + 1
        return count
