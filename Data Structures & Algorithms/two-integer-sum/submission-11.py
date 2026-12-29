class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
            Given:
                array of integers nums and an integer target
                return the indices i and j such that nums[i] + nums[j] == target 

                assume that every input has exactly one pair f indices i and j

                nums = [3,4,5,6], target = 7

                [0,1]

                were on 3 we know we need a 4 to get the target
                iterate through nums and figure out what the compliment we need is
                check if the compliment is in the array return 
                so we want a hashmap for easy O(1) checks

        '''
        compliment_map = defaultdict(int)
        for i, num in enumerate(nums):
            compliment = target - nums[i]
            if compliment in compliment_map:
                return [compliment_map[compliment], i]
            compliment_map[num] = i
            
        