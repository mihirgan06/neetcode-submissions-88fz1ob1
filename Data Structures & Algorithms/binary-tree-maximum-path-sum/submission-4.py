# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        '''
            Given root of a non-empty binary tree
            return the max path sum of any non-empty path


            path ==> sequence of nodes wehre each paur of adjacent nodes has an edge connecting

            similar to max diameter
            we have our helper modify the result while also calculating and returning the max diameter
            start the res at float('-inf') toi accounbt for negative sums

            root = [1,2,3]


            2 + 1 + 3


            anytime we see a path starting from a negative value, we know thats not the max path:
            example:
            root = [-15,10,20,null,null,15,5,-5]

            if we start this path at -5 thats objectively worse than excluding it





        '''
        max_path_sum = float('-inf')
        def dfs(node):
            #base case no node that recursive call should just return 0
            nonlocal max_path_sum
            if not node:
                return 0
            

            left_path_sum =max(0, dfs(node.left))
            right_path_sum = max(0, dfs(node.right))
            max_path_sum = max(max_path_sum, node.val + left_path_sum + right_path_sum)
            return node.val + max(left_path_sum, right_path_sum)
        dfs(root)
        return max_path_sum


            


        