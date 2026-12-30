class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''
            Given: array of length n rotated btwn 1 and n itmes


            return the min from the array
            nums = [3,4,5,6,1,2]
            one of the sides is sorted



        '''
        l,r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        return nums[l]
            
                

        