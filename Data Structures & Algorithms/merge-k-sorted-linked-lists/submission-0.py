# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        '''
            Given array of k linked lists lists
            each list is sorted in ascending order

            return the sorted linked list that is the result of merging all the individual liunked lists

            lists = [[1,2,4],[1,3,5],[3,6]]


             1 --> 1 --> 2 --> 3 --> 3--> 4 --> 5 --> 6

             from all the lists in list we need to find the min value at every point when building our new linked list

             Divide and conquer approach:
             - use merge two lsits as a helper
        '''
        def mergetwolists(list1, list2):
            if not list1 and not list2:
                return None
            if not list1:
                return list2
            elif not list2:
                return list1
            

            dummy = ListNode()
            tail = dummy

            while list1 and list2:
                if list1.val <= list2.val:
                    tail.next = list1
                    list1 = list1.next
                elif list2.val < list1.val:
                    tail.next = list2
                    list2 = list2.next
                tail = tail.next
            if list1:
                tail.next = list1
            else:
                tail.next = list2
            return dummy.next
        #base case: lists is empty
        if not lists:
            return None
        while len(lists) > 1:
            mergedLists = []
            #step by 2 while lists is valid
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if i + 1<len(lists) else None
                mergedLists.append(mergetwolists(l1, l2))
            lists = mergedLists
        return lists[0]



       


                    

        