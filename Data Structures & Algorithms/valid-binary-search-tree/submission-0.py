# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        #we want inner function to track previous node's value so we can compare
        def dfs(node, left, right):
            if node is None:
                return True
                
            if not (node.val < right and node.val > left):
                return False
            
            #checks left and right subtrees for errors
            return (dfs(node.left, left, node.val) and dfs(node.right, node.val, right))
        return dfs(root,float('-inf'),float('inf'))

