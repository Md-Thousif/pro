class Solution:
    def maxProfit(self, nums: list[int]) -> int:
        buy=nums[0]
        ans=0
        for i in range(1,len(nums)):
            if buy>nums[i]:
                buy=nums[i]
            else:
                ans=max(nums[i]-buy,ans)
        return ans

                


            