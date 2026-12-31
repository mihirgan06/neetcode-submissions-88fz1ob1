# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        '''
            head of linked list

            length of 7 --> 
            0 --> 1 --> 2 --> 3 --> 4 --> 5 --> 6
            rewire to
            0 --> 6 --> 1 --> 5 --> 2 --> 4 --> 3


            2 --> 4 --> 6 --> 8
            rewire to
            2 --> 8 --> 4 -> 6
            
            3 part problem
            1) find the middle
            2) reverse second half
            3) rewire the two halves for alternating
            easy

            
        '''
        #step 1: find the middle wit fast slow
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        #save the second half
        second = slow.next
        slow.next = None
        #step 2; reverse
        #now we need to reverse the slow half
        prev = None
        curr = second
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        #curr now points to the head of the reversed half
        #step 3: reverse
        first = head
        second = curr
        dummy = ListNode()
        tail = dummy
        while prev:
            temp1 = first.next
            temp2 = prev.next
            first.next = prev
            prev.next = temp1
            first = temp1
            prev = temp2
            



        

        