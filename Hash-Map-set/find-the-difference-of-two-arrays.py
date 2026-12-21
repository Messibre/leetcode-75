def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        nums1=set(nums1)
        nums2=set(nums2)
        distinct=[[],[]]
        for i in nums1:
            if i in nums2:
                continue
            else:
                distinct[0].append(i)
        for i in nums2:
            if i in nums1:
                continue
            else:
                distinct[1].append(i)
        return distinct
