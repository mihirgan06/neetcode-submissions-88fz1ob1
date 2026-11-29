class Solution:
    def search(self, nums: List[int], target: int) -> int:
        '''
            given: array of distinct nums

            sorted in ascending order and an integer target

            implement a function to search for target within nums
            nums = [-1,0,2,4,6,8], target = 4

            its already sorted in ascending order

            find the middle
            2

            we know the target is > middle so go to the right
            binary search till we find our result
        '''
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            #integer division
            if target > nums[mid]:
                l = mid + 1
            elif target < nums[mid]:
                r = mid - 1
            elif target == nums[mid]:
                return mid
        return -1
        