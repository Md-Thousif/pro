class Solution:
    def uniformArray(self, nums: list[int]) -> bool:
        ans=[]
        for i in range(len(nums)):
            if nums[i]%2==1:
                ans.append(nums[i])
        for j in range(len(nums)):
            if len(ans)>0:
                if nums[j]%2==0:
                    ans.append(ans[0]-nums[j])
            else:
                return True
        return True