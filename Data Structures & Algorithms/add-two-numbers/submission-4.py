# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        '''
            given: two non-empty lists l1, l2

            each represents a non-negative integer

            digits stored in reverse order

            l1 = 3--> 2--> 1
            l2 = 6--> 5 --> 4
            
            simple case:
            build a new lsit iterating through both lists and adding the sum of each place in the new list
            1.  2.  3
            4.  5.  6
            5   7   9

            with carry:
                9
                9
            
            how to handle carry
            you take the 10s place 
            carry the ones place
            8 1
            we want to take the ones and carry the tens place
            18 mod 10
            = 8
            18 // 10 = 1
            carry is the integer division result

            
        '''
        curr1 = l1
        curr2 = l2
        dummy = ListNode()
        tail = dummy
        carry = 0
        while curr1 or curr2 or carry:
            val1 = curr1.val if curr1 else 0
            val2 = curr2.val if curr2 else 0

            total = val1 + val2 + carry

            #save carry and ones value

            carry = total // 10
            ones = total % 10
            tail.next = ListNode(ones)
            tail = tail.next
            if curr1:
                curr1 = curr1.next
            if curr2:
                curr2 = curr2.next
        return dummy.next



            







        