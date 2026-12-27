
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def minDiffInBST(self, root):
        ans=[]
        summ=0
        
        def inorder(node):
            if node==None:
                return 
            inorder(node.left)
            ans.append(node.val)
            inorder(node.right)
        inorder(root)
        i=len(ans)-1
        j=len(ans)-2
        
        res=ans[-1]
        while(j>=0):
            summ=ans[i]
            summ-=ans[j]
            res=min(res,summ)
            i-=1
            j-=1
            
        return res
            


            
        