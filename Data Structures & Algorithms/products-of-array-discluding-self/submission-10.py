class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
            Given: integer array nums
            return an array output --> output[i] is the product of all elements of nums except nums[i]
            with division op --> just divide the product of the entire array by each element and store in res

            DONT USE DIVISION OPERATOR
            nums = [1,2,4,6]
            prefix and postfix approach:
            - prefix build from the left
            - posffix buld from the right
            stre prefix and posfix as integers and build in a res array
        '''
        prefix = 1
        postfix = 1
        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res
