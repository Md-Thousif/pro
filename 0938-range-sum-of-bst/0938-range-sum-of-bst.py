class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def rangeSumBST(self, root, low, high):
        ans=[]
        summ=0
        def inorder(node):
            if node==None:
                return
            inorder(node.left)
            if node.val>=low and node.val<=high:
                ans.append(node.val)
            inorder(node.right)
        inorder(root)
        for res in ans:
            summ+=res
        return summ

        