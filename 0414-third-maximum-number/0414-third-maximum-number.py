class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums=sorted(nums)
        c=0
        k=nums[-1]
        for i in range(len(nums)-1,-1,-1):
            if nums[i]>nums[i-1]:
                c+=1
                if c==2:
                    k=nums[i-1]
                    return k
        return k