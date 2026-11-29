# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        '''
            Given the head of a singly linked lsit
            [2,4,6,8]
            rewire such that
            2,8,4,6


            wire the first node to the last node
            then the second node to the next to last node and so on

            head = [2,4,6,8,10]
            2, 10, 4, 8, 6
            

            3 part problem
            1. find the middle
                tortoise and hare algorithm
                when fast hits the end slow is at the middle
                
            2. split the list
            3. reverse the second half
            4. rewire together 

        '''

        slow, fast = head, head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        #save the second half with a new pointer called second

        second = slow.next
        #cut off the first half from the second half

        slow.next = None

        #next step is to reverse the second half

        prev = None

        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        #now prev is the head of the reversed second half
        #rewire the list
        dummy = ListNode()
        tail = dummy
        first = head
        while prev:
            temp1 = first.next
            temp2 = prev.next
            first.next = prev
            prev.next = temp1
            first = temp1
            prev = temp2
            

            







        