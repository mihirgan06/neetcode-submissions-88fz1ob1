class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''
            Given: integer array nums
            return true f any value appears more than once

            create a hashmap with counts for each value
            iterate through nums and build count
            iterate through counts hashmap and if we see 2 return true
            else false
        '''
        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1
        for num, count in counts.items():
            if count >= 2:
                return True
        return False
        
        