# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        '''
            GIven: head of a singly linked list
            reverse the lsit and reutrn the new beginning of the list

            head = [0, 1, 2, 3]
            return 3 --> 2 --> 1 --> 0
            Algorithm:
            1) iterate through the list
            2) rewire each arrow so the nodes point backward 
            3) dont use the head to iterate so we dont destroy the list


        '''
        if not head:
            return None
        curr = head
        prev = None

        while curr:
            #save the current next
            nxt = curr.next
            #rewire current arrow to point back
            curr.next = prev
            #move that prev pointer to the current
            prev = curr
            #move current to next
            curr = nxt
            
        return prev




        