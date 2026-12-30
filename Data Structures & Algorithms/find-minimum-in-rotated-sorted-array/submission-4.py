class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''
            Given: array of length n --> originally sorted in ascending order
            rotated between 1 and n times
            each rotation moves last element to the front

            nums = [1,2,3,4,5,6]
                [6,1,2,3,4,5] 1 time
                [5,6,1,2,3,4] 2 times
                [4,5,6,1,2,3] 3 times
             --> [3,4,5,6,1,2] 4 times
            
            nums = [3,4,5,6,1,2]
            1
            obv we can just take the min --> O(n)
            O(log n)
            --> 
            Binary search
            l, r pointers
            mid = l + r // 2
            we have 3 points of access
            mid, l, r
            nums[mid]
            nums[l]
            nums[r]
            if nums[mid] <= nums[l] --> the min is either mid or on the right side
            elif nums[mid] > nums[l] --> min is on the left side
            all elements are unique

        '''
        l, r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        return nums[l]
            












