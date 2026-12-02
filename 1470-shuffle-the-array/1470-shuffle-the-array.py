class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        trav=len(nums)//2
        ans=[]
        i=0
        while(i<trav and trav<len(nums)):
            ans.append(nums[i])
            i+=1
            ans.append(nums[trav])
            trav+=1
        return ans
