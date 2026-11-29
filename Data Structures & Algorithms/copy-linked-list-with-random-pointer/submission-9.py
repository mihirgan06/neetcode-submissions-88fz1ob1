"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        '''
            Given head of a linked list of length n


            each node contains a random pointer and a next node

            create a deep copy of the lsit

            use a hashmap
            first pass store all the next pointers

            second pass all the random pointers

        '''
        if head is None:
            return None

        oldtoNew = {}
        curr = head
        #first pass mapping of all the nodes to copies

        while curr:

            oldtoNew[curr] = Node(curr.val)
            curr = curr.next
        
        curr = head
        while curr:
            #store the copy
            copy = oldtoNew[curr]
            copy.next = oldtoNew.get(curr.next)
            copy.random = oldtoNew.get(curr.random)
            curr = curr.next
        return oldtoNew[head]
        
            


        



        