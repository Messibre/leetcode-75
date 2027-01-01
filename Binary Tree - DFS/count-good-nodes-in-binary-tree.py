class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count=0
        def findgood(node:TreeNode , x):
            nonlocal count
            if not node:
                return
            if node.val >= x:
                count+=1
                x=node.val
            findgood(node.left,x)
            findgood(node.right,x)
        findgood(root, root.val) 
        return coun
