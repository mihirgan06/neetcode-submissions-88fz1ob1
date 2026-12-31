class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''
        given: array of lenght n originally asc order

        now been rotated btwn 1 and n times

        [1,2,3,4,5,6]
        [3,4,5,6,1,2] --> 4 rotations

        O(n) obv just find min in the arrya
        nums = [3,4,5,6,1,2]

        l and r (0 and 5)
        mid = 2

        we keep narrowing the range

        [3,4,5,6,1,2]
        mid = 2 --> nums[mid] = 5
        one side is sorted

        [4,5,6,7]







        '''
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2
            #find the mid
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        return nums[l]
