class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        m={}
        for i in range(len(nums)):
            if nums[i] not in m:
                m[nums[i]]=1
            else:
                m[nums[i]]+=1
        for x in m:
            if(m[x]==1):
                return x
        return 0
        