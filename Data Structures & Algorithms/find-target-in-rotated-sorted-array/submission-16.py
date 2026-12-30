class Solution:
    def search(self, nums: List[int], target: int) -> int:
        '''
            Given: array of length n originally sorted in ascending order
            rotated between 1 and n times
            each rotation moves last eleent to the front

            nums = [3,4,5,6,1,2], target = 1

            [1,2,3,4,5,6]
            [6,1,2,3,4,5]
            5,6,1,2,3,4
            4,5,6,1,2,3
            3,4,5,6,1,2
            nums = [3,4,5,6,1,2], target = 1
            O(n):
            iterate through
            and check for equality with the target

            O(logn)
            --> bianry search
            l, r = 0, len(nums) - 1
            mid = l + r // 2
            3 points of reference along with the target
            either side of the array is osrted
            3,4,5,6  6--> mid
            1,2 --> sorted and were looking for a target of 1
            l = mid + 1
            target < mid < left side
            target = 4
            target < mid 
            3,4,5,6,1,2

            3 < 6




        '''
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            #now weve identified the mid index
            if nums[mid] == target:
                return mid

            elif nums[l] <= nums[mid]:
                #is the target on left side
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
                    

            
        