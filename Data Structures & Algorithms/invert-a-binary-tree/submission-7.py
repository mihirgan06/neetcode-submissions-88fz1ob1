# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        '''
            given root of a binary tree
            invert the binary tree
            swap right and left nodes
            then return root

        '''
        if not root:
            return None
        root.left, root.right = root.right, root.left
        #call recursively on both subtrees then return root
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root


        