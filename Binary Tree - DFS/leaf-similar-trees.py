class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        result=[]
        def find_leafs(node:TreeNode, ):
            if not node:
                return 
            if not node.left and not node.right:
                result.append(node.val)
                return
            find_leafs(node.left)
            find_leafs(node.right)            
        find_leafs(root1)
        leafs1=result
        result=[]
        find_leafs(root2)
        leafs2=result
        return leafs1 == leafs2
