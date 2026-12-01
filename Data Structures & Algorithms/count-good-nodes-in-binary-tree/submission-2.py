# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#with global variable

goods = 0

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        global goods
        #resets before each call to this mother function
        goods = 0
        def visit(node,biggest):
            #import the global variable
            global goods

            if node is None:
                return
            if node.val >= biggest:
                biggest = node.val
                goods += 1
            
            #update goods from the left and right branches
            visit(node.left,biggest)
            visit(node.right,biggest)

        #to be safe, make sure root is non empty before you use it
        if root is not None:
            visit(root,root.val)
        
        return goods