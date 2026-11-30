# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        '''
            given roots of two binary trees p and q
            return true if the trees are equivalent
            otherwise return false
            recursively check if the subtrees are the same
        '''
        if not p and not q:
            return True
        if not p or not q:
            return False

        if p.val != q.val:
            return False
        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)
        if left and right:
            return True
        else:
            return False

        
        