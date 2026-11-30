# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        '''
            given teh root of a binary tree
            return true if a valid BST otehrwise return false

            left subtree contains only nodes with vals < node value
            right subtree contains nodes greater than the node key
            both right and left are also valid bsts
            so we need ot recurse down both sides


            set up boundaries for our helper low, high
            initialized to -inf and inf for our final call

        '''

        def dfs(low, node, high):
            #emoty tree is vacuously a BST
            if not node:
                return True
            
            if node.val <= low or node.val >= high:
                return False
            

            left = dfs(low, node.left, node.val)
            right = dfs(node.val, node.right, high)
            if left and right:
                return True
        if dfs(float("-inf"), root, float("inf")):
            return True
        return False
        



            
        