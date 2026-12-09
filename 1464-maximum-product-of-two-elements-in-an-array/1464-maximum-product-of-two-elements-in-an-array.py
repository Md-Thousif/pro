import heapq
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        summ=1
        ans=[]
        for i in range(len(nums)):
           
            heapq.heappush(ans,-nums[i])
    
        a=-heapq.heappop(ans)
        b=-heapq.heappop(ans)
        a=a-1
        b=b-1
        summ=a*b
        return summ
            

        
        