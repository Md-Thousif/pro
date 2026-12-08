import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        ans=[]
        a=0
        b=0
        for i in range(len(stones)):
            heapq.heappush(ans,(-stones[i]))
        while(len(ans)>1):
            a=-heapq.heappop(ans)
            b=-heapq.heappop(ans)
            if a!=b:
                heapq.heappush(ans,-(a-b))
        if len(ans)==1:
            return -ans[0]
        return 0
        