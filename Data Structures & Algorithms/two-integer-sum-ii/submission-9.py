class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        '''
            Given array of integers numbers sorted in nondec order

            return the 1-indexed indices of 2 numbers [index1, index2] such that they add up to target
            and index1 < index 2

            dont use same number

            numbers = [1,2,3,4], target = 3

            target = 3
            start two pointers
            at index 0 and index 3

            we know its sorted so if the sum of the two numbers > target
            then mov ethe right pointer left to get a smaller sum
            vice versa if smaller sum move left right
            return the two indices + 1 since 1-indexed
        '''
        l, r = 0, len(numbers) - 1
        while l < r:
            two_sum = numbers[l] + numbers[r]
            if two_sum > target:
                r -= 1
            elif two_sum < target:
                l += 1
            else:
                #we have a match
                return [l + 1, r + 1]
        
        