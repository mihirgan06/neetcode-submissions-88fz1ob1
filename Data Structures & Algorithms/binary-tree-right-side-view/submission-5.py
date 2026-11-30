# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        '''
            Return the valkues of the ndoes that are visible from the right side

            if there exists a right node then we def append those values
            if thres no right value then we append the left value
            at every single depth we append 


            level variable at every level we append to our res array

        '''
        res = []
        def dfs(node, depth):
            if not node:
                return
            
            if depth == len(res):
                res.append(node.val)
                
            dfs(node.right, depth + 1)
            dfs(node.left, depth + 1)
            
                
        dfs(root, 0)
        return res
            


