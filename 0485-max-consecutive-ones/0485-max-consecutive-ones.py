class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        c=0
        ans=0
        for i in range(len(nums)):
            if nums[i]==1:
                c+=1
            else:
                ans=max(c,ans)
                c=0
        ans=max(c,ans)
        return ans