# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #dfs while holding a value then putting smallest (it is binary tree so left should always yield a smaller value, then put the root then go right)
        #as bryan said, keep going left, put left most nodes 

        smallToLarge = [0]
        def dfs(node):
            if node is None:
                return
            
            #get smallest node from the left
            dfs(node.left)
            #append the current value (smallest that we have not appended yet)
            smallToLarge.append(node.val)
            #then search the larger side
            dfs(node.right)
        dfs(root)
        return smallToLarge[k]
