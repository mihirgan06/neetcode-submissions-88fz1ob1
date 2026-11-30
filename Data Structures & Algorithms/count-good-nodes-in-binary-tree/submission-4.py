# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        '''
            Within a binary tree, a node x is considered good if the path from the root of the tree to node x
            contains no nodes greater than the value of node x



            root = [2,1,1,3,null,1,5]

            start a dfs exploring left and right

            have a max variable set up starting as node value
            check if we have a new max value
        '''
        
        count = 0
        def dfs(node, max_seen_so_far):
            nonlocal count
            if not node:
                return 0
            #we encounter a ndoe value thats greater than anything seen this far
            if node.val >= max_seen_so_far:
                count +=1
            highest = max(max_seen_so_far, node.val)

            dfs(node.left, highest)
            dfs(node.right, highest)
            return count
        return dfs(root, root.val)
            
            
            

            
            


            