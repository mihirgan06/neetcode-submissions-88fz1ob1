# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        '''
            given: head of a linked list and an integer n
            remove the nth node form the end of the list and return its head

            head = [1,2,3,4], n = 2

            2nd to last node is the 3
            we want to remove 3

            so ideally we stop right before 3
            have fast start n nodes before slow
            when fast is at the end, slow is right before the node we want to delete
            so just rewire slow to point around that node and remove it

        '''
        if not head:
            return None
        dummy = ListNode(0, head)
        slow, fast = dummy, dummy

        for i in range(n):
            fast = fast.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return dummy.next
            
        