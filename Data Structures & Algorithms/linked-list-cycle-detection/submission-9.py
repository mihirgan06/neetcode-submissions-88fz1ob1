# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        '''
            Given beginning of a linked lsit head
            return true if there is a cycel in the linked list otherwise return false

            cycle if at least one node in the lsit can be visited again

            SLOW FAST POINTER ALGO
            - start tow pointers at head
            - fast moves two nodes forward at a time
            - slow moves one forward at a time
            - while fast.next exists if it equals slow then return true
        '''

        slow, fast = head, head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if slow == fast:
                return True
        return False