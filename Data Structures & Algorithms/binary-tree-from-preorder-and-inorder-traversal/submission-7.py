# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        #preorder visits node, then left subtree, then right subtree
        #inorder visits left subtree, node, then right 

        i = 0  # track preorder
        j = 0  # track inorder

        def dfs(stop: int):
            nonlocal i, j

            if i == len(preorder) or inorder[j] == stop:
                return None
            
            node = TreeNode(preorder[i])
            i += 1

            node.left = dfs(node.val)
            j += 1
            
            node.right = dfs(stop)

            return node

        tree = dfs(float('inf'))

        return tree
        
