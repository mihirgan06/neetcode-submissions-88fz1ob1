class Solution:
    def search(self, nums: List[int], target: int) -> int:
        '''
            Given: array of length n sorted in asc order
            rotated btwn 1 and n times

            nums = 1,2,3,4,5,6
            [3,4,5,6,1,2] --> 4 rotations
            [1,2,3,4,5,6] --> 6 times

            return the index of target within nums or -1 if not present
            nums = [3,4,5,6,1,2], target = 1

            l = 0, r = 5
            mid = 2
            nums[mid] = 5
            one of the two sides is sorted





        '''
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            #we immediately find the target
            if nums[mid] == target:
                return mid
            #left side
            elif nums[l] <= nums[mid]:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1

