import heapq
class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        ans=[""]*len(score)
        val=[]
        for i in range(len(score)):
            heapq.heappush(val,(-score[i],i))
        rank=1
        while val:
            neg,inx=heapq.heappop(val)
            if rank==1:
                ans[inx]="Gold Medal"
            elif rank==2:
                ans[inx]="Silver Medal"
            elif rank==3:
                ans[inx]="Bronze Medal"
            else:
                ans[inx]=str(rank)
            rank+=1
        return ans
        