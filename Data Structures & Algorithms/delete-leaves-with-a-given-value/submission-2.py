# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        #to determine if a node is leaf node, we check its left and right and if their dfs returns None, then boom we have our leaf node.
        #to delete a LEAF node with value target, I think we set the node we are on to None, or just return None

        #questions to ask 
        #is our current node's value a leaf node?
        #no -> recurse on our left and right trees asking the same question
        #yes -> return None

        #if it is a leaf node with target value, maybe return a value 1 and have that as a flag for that child node to be deleted.
        if root is None:
            return None

        #not leaf node, save left and right trees with updated tree
        root.left = self.removeLeafNodes(root.left,target)
        root.right = self.removeLeafNodes(root.right,target)

        #is leaf node + target? return 1 else return None
        if root.left == None and root.right == None and root.val == target:
                return None
        


        return root