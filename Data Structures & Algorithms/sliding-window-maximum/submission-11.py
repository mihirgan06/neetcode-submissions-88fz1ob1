from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        '''
            given: array of integers nums and integer k
            sliding window of size k starting at lewft edge
            window slides one position right until right edge

            return a list iwth the max element in the window at each steop

            nums = [1,2,1,0,4,2,6], k = 3
            brute force iterate with the fixed window


            first window [1,2,1] --> 2
            append 2 to res
            slide by 1 2, 1, 0 --> 2

            repeated work: 2 numbers are staying in thw indow at each step
            
            Deque Approach O(n):
            [1,2,3,4] k = 3
            - deque is always decreasing order
            - deque can store the indices of elements in decreasing order of values
            - front of the deque holds the index of the current window's max
            - smaller elements behind a bigger value are useless
            remove them when pushing a new number
            - adding and removing O(1) * O(n) --> O(n)
            - queue is always in decreasing order 
            - use a deque over a stack so we can add/remove from both sides in O(1) time

            [8,7,6,9] k = 2
            queue:
            we can add the 7 because 7 < 8

            [8, 7]
            res = [8]
            [7,6]
            8 no longer in bounds so pop it form the queue so use popleft
            6 < 7 so we can dd the 6 because its in decreasing order
            [6,9]
            6 < 9
            pop the 7 from the left
            pop the 6 from the right bc 6 < 9



        '''
        res = []
        l, r = 0, 0
        q = deque()


        while r < len(nums):
            while q and nums[r] > nums[q[-1]]:
                #while smaller values exist pop
                #pop all the smaller values
                q.pop()
            #append r
            q.append(r)

            #remove left val from window
            if l > q[0]:
                q.popleft()
            #check that window is size k
            if (r + 1) >= k:
                res.append(nums[q[0]])
                l += 1
            r += 1
        return res
