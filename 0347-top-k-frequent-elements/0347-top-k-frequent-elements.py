import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        m=Counter(nums)
        ans=[]
        nums1=[]
        for x,l in m.items():
            heapq.heappush(ans,(l,x))
            if len(ans)>k:
                heapq.heappop(ans)
        for j,m in ans:
            nums1.append(m)
        return nums1
        

        