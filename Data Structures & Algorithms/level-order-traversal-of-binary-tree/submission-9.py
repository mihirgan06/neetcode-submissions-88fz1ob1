# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        '''
            given root: return the level order traversal as a nested list
            iterate through the tree with bfs
            root = [1,2,3,4,5,6,7]

            process in FIFO with a queue
            append an entire level at a time to res
        '''
        res = []
        q = deque()
        if not root:
            return []
        q.append(root)
        while q:
            level = []
            for i in range(len(q)):
                
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(level)
        return res
                
                


