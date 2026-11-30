# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        '''
            Given a BST where all node values are unique, and two nodes from the tree p and q
            return the lca for the two nodes p and q


            root = [5,3,8,1,4,7,9,null,2], p = 3, q = 8

            the lca is the root
            if p and q are in differnet subtrees the root is the lCA

            use the properties of the BST
            everything left of the node is < root
            everything right of the node is > root
        '''

        def dfs(node):
            if not node:
                return 0
            if p.val == node.val or q.val == node.val:
                return node
            if p.val < node.val and q.val > node.val:
                return node
            elif p.val > node.val and q.val < node.val:
                return node
            
            elif p.val < node.val and q.val < node.val:
                return dfs(node.left)
            elif p.val > node.val and q.val > node.val:
                return dfs(node.right)
            return node
        return dfs(root)
            
            
        