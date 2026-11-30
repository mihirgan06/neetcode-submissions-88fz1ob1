# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        '''
            Given roots of two binary trees root and subRoot
            return True if there is a subtree of root with the same structure and node values of subroot
            false otherwise

            subtree of a binary tree is a valid tree that consists of a node in tree and all its descendents

            all the descendents must match


        '''

        def sameTree(root, subroot):
            if not root and not subroot:
                return True
            
            if not root or not subroot:
                return False
            if root.val != subroot.val:
                return False

            left = sameTree(root.left, subroot.left)
            right = sameTree(root.right, subroot.right)

            if left and right:
                return True
            else:
                return False
        if not root:
            return False
        if sameTree(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)