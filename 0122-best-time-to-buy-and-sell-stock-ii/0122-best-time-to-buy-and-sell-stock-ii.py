class Solution:
    def maxProfit(self, nums: list[int]) -> int:
        buyy=nums[0]
        ans=0
        for i in range(1,len(nums)):
            if buyy>nums[i]:
                buyy=nums[i]
            else:
                ans+=nums[i]-buyy
                buyy=nums[i]
        return ans