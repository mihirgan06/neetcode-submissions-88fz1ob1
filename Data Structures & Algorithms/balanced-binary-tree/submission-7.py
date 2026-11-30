# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        '''
            Given a binary tree: return true if height balanced false otherwise

            calculate the height for both trees in a helper
            check if the heights differ by more than 1 if so return false



        '''
        def dfs(node):
            if not node:
                return 0, True
            left_height, left = dfs(node.left)
            right_height, right = dfs(node.right)
            balanced = (left and right and abs(left_height - right_height) <= 1)
            curr_height = 1 + max(left_height, right_height)
            return curr_height, balanced
        return dfs(root)[1]

            
            
        
        