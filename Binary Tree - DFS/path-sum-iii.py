class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        count=0
        locsum=0
        def adder(node:TreeNode):
            nonlocal count
            nonlocal locsum
            if not node:
                return
            locsum += node.val
            if locsum == targetSum:
                count += 1
            adder(node.left ) 
            adder(node.right)
            locsum -= node.val
        def traverse(node: TreeNode | None):
            if not node:
                return
            adder(node)  
            traverse(node.left)
            traverse(node.right)
        traverse(root)
        return count
