# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        '''
            diameter of a binary tree is the length of the longest path between any two nodes

            length between two nodes is the number of edges between the two nodes

            helper returns the max depth and updates res

            root = [1,null,2,3,4,5]



        '''

        res = 0
        def dfs(node):
            nonlocal res
            if not node:
                return 0
            #best diameter in the left subtree
            left = dfs(node.left)
            #best diameter encountered in right subtree

            right = dfs(node.right)
            res = max(res, left + right)


            return 1 + max(dfs(node.left), dfs(node.right))
        dfs(root)
        return res 
            
        