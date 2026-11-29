# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        '''
            Given beginning of a singly linked lsit head

            reverse the list and return new beginning

            head = [0,1,2,3]

            return 3 --> 2 --> 1 --> 0

            curr = head (0)
            prev = none
            head.next should point to prev
            and then we advance prev



            start at the root node

            iterate through reversing the arrows throughout
            then return the start as the end of the list
            we can have an iterator serve as the new head




        '''
        curr = head
        prev = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev






        