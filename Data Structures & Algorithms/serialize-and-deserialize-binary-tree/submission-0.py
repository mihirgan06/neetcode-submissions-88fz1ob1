# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    '''
    we should encode the tree into a string:
    serialize:
        convert the tree values into a string


    
    deserialize:




    '''
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        if root is None:
            return ""
        def dfs(node):
            if node is None:
                res.append("N")
                return
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ",".join(res)

        

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        vals = data.split(",")


        i = 0
        def dfs():
            nonlocal i
            if vals[i] == "N":
                i += 1
                return None
            #type
            node = TreeNode(int(vals[i]))
            i += 1

            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()