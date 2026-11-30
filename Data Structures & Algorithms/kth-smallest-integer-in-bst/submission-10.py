# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        '''
            Given root of a BST and an integer k, return the kth smallest value (1 indexed) in the tree

            BST 
            - everything lewft of the node is < nodes key
            - everythign right is greater tant he nodes key
            - both the left and right subtrees are also BSTs

            root = [2,1,3], k = 1

            if k = 1 this is the smallest node so the leftmost node

            root = [4,3,5,2,null], k = 4

            the 4th smallest node is the second largest
            - start by going as left as possible


        '''
        
        res = 0
        count = 0
        def dfs(node):
            nonlocal res
            nonlocal count
            if not node:
                return
            #start by going left
            dfs(node.left)

            count += 1
            if count == k:
                res = node.val
            return dfs(node.right)
        dfs(root)
        return res
            
           
            



