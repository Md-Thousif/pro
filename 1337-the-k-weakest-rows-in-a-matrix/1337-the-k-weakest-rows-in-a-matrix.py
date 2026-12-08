import heapq
class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        ans=[]
        res=[]
        c=0
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                if mat[i][j]==1:
                    c+=1
            heapq.heappush(ans,(-c,-i))
            c=0
            if len(ans)>k:
                heapq.heappop(ans)
        ans.sort(reverse=True)
        for n,row in ans:
            res.append(-row)
        return res

        