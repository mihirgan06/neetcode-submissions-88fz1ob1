class Solution:
    def search(self, nums: List[int], target: int) -> int:
        '''
            Given: array of length n originally sorted in ascneding order

            it has now been rotated between 1 and n times

            nums = [1,2,3,4,5,6]
            --> [3,4,5,6,1,2] if rotated 4 times
            nums = [3,4,5,6,1,2], target = 1

            set up a mid
            check if target is betwen the mid and left point

        '''
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            #one of the two sides is sorted
            if nums[mid] == target:
                return mid
            elif nums[l] <= nums[mid]:
                #the left side is sorted
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                #right side is sorted
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
        return -1