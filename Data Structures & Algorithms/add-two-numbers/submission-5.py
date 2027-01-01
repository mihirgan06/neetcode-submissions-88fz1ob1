# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        '''
            Given: 2 non empty linked lists l1 and l2

            digits stored in reverse order
            321 -->  1 --> 2 --> 3
            l1 = [1,2,3], l2 = [4,5,6]

            1 2 3
            4 5 6
            5 7 9 --> result is also in reverse order

            CARRY:
            if the result is >= 10 we have a carry

            digit and carry
            we keep the ones place and carry the 10s

            9 + 9
            = 18 
            18// 10 = 1
            1 is the carry
            
            18 % 10 = 8
            8 is the digit
        '''
        curr1 = l1
        curr2 = l2
        carry = 0
        # we need to make a new list
        dummy = ListNode()
        tail = dummy

        while curr1 or curr2 or carry:
            val1 = curr1.val if curr1 else 0
            val2 = curr2.val if curr2 else 0

            total = val1 + val2 + carry

            carry = total // 10
            ones = total % 10
            tail.next = ListNode(ones)
            tail = tail.next
            if curr1:
                curr1 = curr1.next
            if curr2:
                curr2 = curr2.next
        return dummy.next



        