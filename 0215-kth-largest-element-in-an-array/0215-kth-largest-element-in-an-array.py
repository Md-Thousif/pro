import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        ans=[]
        for i in range(len(nums)):
            heapq.heappush(ans,-(nums[i]))
        while k-1>0:
            heapq.heappop(ans)
            k-=1
        return -ans[0]
        