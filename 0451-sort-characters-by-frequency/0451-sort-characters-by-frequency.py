import heapq
class Solution:
    def frequencySort(self, s: str) -> str:
        m={}
        ans=[]
        res=""
        for i in range(len(s)):
            if s[i] in m:
                m[s[i]]+=1
            else:
                m[s[i]]=1
        for key,num in m.items():
            heapq.heappush(ans,(-num,key))
        while ans:
            v,k=heapq.heappop(ans)
            while(v!=0):
                res+=k
                v+=1
        return res
        
        