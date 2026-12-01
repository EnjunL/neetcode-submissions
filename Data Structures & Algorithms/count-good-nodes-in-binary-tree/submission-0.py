# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


#need to store the biggest number encountered so far, if we get to the next node whether its left or right, and that node is bigger than the biggest number encountered so far, we update good nodes by 1 and also update biggest node seen so far. I think we keep a left and right biggest per node which gets passed down from above.
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        #we need to keep track of the biggest value too as we traverse
        def countNodes(node,biggest):
            if not node:
                return 0
            
            if node.val >= biggest:
                good = 1
                biggest = node.val
            else:
                good = 0
            
            #adds up the left and right sides along with the current count of good
            return(good+countNodes(node.left,biggest)+countNodes(node.right,biggest))
        #call our helper function with our given input
        return countNodes(root,root.val)

        
        

