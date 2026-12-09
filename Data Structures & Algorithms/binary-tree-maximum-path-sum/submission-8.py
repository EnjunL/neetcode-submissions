# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from functools import cache

@cache
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        #need to keep track of a max sum
        #every node, get the sum of that subtree, each node just returns own value
        res = [root.val]
        #arr=[]

        #return max path without splitting
        def dfs(node):
            if node is None:
                return 0
                
            leftMax=dfs(node.left)
            rightMax= dfs(node.right)
            leftMax,rightMax=max(leftMax,0),max(rightMax,0)

            #compute max path sum WITH split
            res[0] = max(res[0], node.val + leftMax + rightMax)

            #Without Split
            return node.val + max(leftMax,rightMax)

        dfs(root)
        return res[0]