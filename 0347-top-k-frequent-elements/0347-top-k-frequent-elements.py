import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        m={}
        ans=[]
        nums1=[]
        for i in range(len(nums)):
            if nums[i] in m:
                m[nums[i]]+=1
            else:
                m[nums[i]]=1
        for x,l in m.items():
            heapq.heappush(ans,(l,x))
            if len(ans)>k:
                heapq.heappop(ans)
        for j,m in ans:
            nums1.append(m)
        return nums1
        

        