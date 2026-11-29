# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        '''
            given root of a binary tree return its depth
            depth = number of nodes longest path from the root node down to farthesr leaf nodes


        '''
        if not root:
            return 0
        #1 for the root + the max of the two depths
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
        
        