# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        '''
            Given: head of linked list and integer n
            remove nth node from end of list and return the head
            head = [1,2,3,4], n = 2

            remove the 2nd node from the end of the list
            so remove 3
            [1,2,4]
            slow and fast pointer
            move the fast pointer n nodes ahead of the slow pointer

            1 --> 2 --> 3 --> 4

            before we start fast is already one node ahead of the slow node
            then while fast slow will point before the node to remove

        '''
        if not head:
            return None
        #remove dummy in case the node to remove is the head
        dummy = ListNode(0, head)
        slow, fast = dummy, dummy
        
        for i in range(n):
            fast = fast.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return dummy.next
        
        