class Solution:
    def heightChecker(self, heig: list[int]) -> int:
        nums=sorted(heig)
        c=0
        for i in range(len(heig)):
            if nums[i]!=heig[i]:
                c+=1
        return c