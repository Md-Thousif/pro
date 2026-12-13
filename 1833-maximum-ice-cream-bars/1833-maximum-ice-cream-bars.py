class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        costs=sorted(costs)
        count=0
        summ=0
        for i in range(len(costs)):
            summ+=costs[i]
            if(summ<=coins):
                count+=1
            else:
                summ-=costs[i]
        return count
            
            