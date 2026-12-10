import heapq
class Solution:
    def getFinalState(self, nums: List[int], k: int, mul: int) -> List[int]:
        ans=[]
        for i in range(len(nums)):
            heapq.heappush(ans,(nums[i],i))
        while k>0:
            val,inx=heapq.heappop(ans)
            nums[inx]=val*mul
            heapq.heappush(ans,(nums[inx],inx))
            k-=1
        return nums
            
