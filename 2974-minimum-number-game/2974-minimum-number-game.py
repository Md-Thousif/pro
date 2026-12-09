import heapq
class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        arr=[]
        ans=[]
        for i in range(len(nums)):
            heapq.heappush(arr,nums[i])
        while arr:
            alice=heapq.heappop(arr)
            bob=heapq.heappop(arr)
            ans.append(bob)
            ans.append(alice)
        return ans
        