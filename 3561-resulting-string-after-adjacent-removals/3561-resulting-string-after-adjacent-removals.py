class Solution:
    def resultingString(self, s: str) -> str:
        ans=[]
        for i in range(len(s)):
            if len(ans)>0:
                if s[i]=='a' and ans[-1]=='z':
                    ans.pop()
                elif s[i]=='z' and ans[-1]=='a':
                    ans.pop()
                elif ord(s[i])-1 ==ord(ans[-1]):
                    ans.pop()
                elif ord(s[i])+1 ==ord(ans[-1]):
                    ans.pop()
                else:
                    ans.append(s[i])
            else:
                ans.append(s[i])
        return "".join(ans)