class Solution:
    def replaceDigits(self, s: str) -> str:
        ans=""
        for i in range(len(s)):
            if s[i].isdigit():
                curr=ord(ans[-1])
                val=int(curr)+int(s[i])
                ans+=chr(val)
            else:
                ans+=s[i]
        return ans
