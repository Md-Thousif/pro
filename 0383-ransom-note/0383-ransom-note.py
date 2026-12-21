from collections import Counter
class Solution:
    def canConstruct(self, ran: str, mag: str) -> bool:
        count=Counter(ran)
        count1=Counter(mag)
        count.subtract(count1)
        for val in count.values():
            if val>0:
                return False
        return True
            

      
        
