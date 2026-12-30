class Solution:
    def search(self, nums: List[int], target: int) -> int:
        '''
            Given array of nums, sorted in aschedning order
            and target
            implemnt a fiunction to search for target within nims
            is it exists return index else - 1
            nums = [-1,0,2,4,6,8], target = 4


            l = 0, r = 5
            mid = 5 + 0 // 2 --> 2
            target > 2 --> search right side
            rerun binary search

        '''
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2

            if nums[mid] < target:
                #check the right side
                l = mid + 1
            elif nums[mid] > target:
                r = mid - 1
            else:
                return mid
        return - 1