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
            given head of linked list of length n
            each node has next and random pointer 
            random points to any node in the list or null

            create a deep copy of the list

            deep copy should have n new nodes
            original value
            next pointer
            random pointer to the new node
            use a hashmap
            first copy all the ndoes over
            then copy all the next and random pointers
        '''
        oldtoNew = {}
        curr = head
        while curr:
            oldtoNew[curr] = Node(curr.val)
            curr = curr.next
        #now we need to get all the next and random pointers
        curr = head
        while curr:
            #store the copy
            copy = oldtoNew[curr]
            copy.next = oldtoNew.get(curr.next)
            copy.random = oldtoNew.get(curr.random)
            curr = curr.next
        return oldtoNew.get(head)
        



        