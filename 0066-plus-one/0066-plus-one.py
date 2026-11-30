class Solution:
    def plusOne(self, dig: list[int]) -> list[int]:
        for i in range(len(dig)-1,-1,-1):
            if dig[i]<9:
                dig[i]+=1
                return dig
            else:
                dig[i]=0
        dig.insert(0,1)
        return dig

