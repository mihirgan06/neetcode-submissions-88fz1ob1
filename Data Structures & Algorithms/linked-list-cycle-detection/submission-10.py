# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        '''
            Given head return true if there is a cycle else return false
            head = [1,2,3,4], index = 1
            4 points back to 2 --> cycle

            we dont have index

            Slow and Fast pointer:
            - start a slow and fast pointer at head
            - slow moves one pointer at a tiome
            - fast moves 2 at a time
            - if slow == fast --> cycle
            - else return fasle
        '''

        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
        