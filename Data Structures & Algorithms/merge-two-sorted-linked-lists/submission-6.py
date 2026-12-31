# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        '''
            Given: heads of two sorted linked lsits list1 and list2

            merge the two linked lists into one sorted linked list
            return the head of the new sorted linked list


            1 --> 2 --> 4
            1 --> 3 --> 5
            

            two pointers one for each list
            build the new linked list with a dummy node


        '''
        if not list1 and not list2:
            return None
        if not list1:
            return list2
        elif not list2:
            return list1
        dummy = ListNode()
        tail = dummy
        curr1, curr2 = list1, list2

        while curr1 and curr2:
            if curr1.val <= curr2.val:
                tail.next = curr1
                curr1 = curr1.next
            else:
                tail.next = curr2
                curr2 = curr2.next
            tail = tail.next
        #after finishing the itr for both check if theres still any elements in either list
        if curr1:
            tail.next = curr1
        else:
            tail.next = curr2
        return dummy.next