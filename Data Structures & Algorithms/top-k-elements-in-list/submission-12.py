class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
            Given: integer array nums and integer k
            return the k most frequent elements within the array
            nums = [1,2,2,3,3,3], k = 2

            bucket sort
            - have an array of size of nums
            - why size of nums
            - each index of the array corresponds to how many times ht eelement shows up
            - the most an element cna show up is the length of the array


            - so like for the above example

            [0, 1, 2, 3]
            0 elements show up 0 times
            1 element shows up 1 time
            2 shows up 2 times
            3 shows up 3 times
            multiple items can show up the same number of times so nested array so empty array slot not 0


            




        '''
        counts = defaultdict(int)
        #build our bucket sort array
        bucket_sort = [[] for i in range(len(nums) + 1)]
        #build up the counts hashmap
        for i in range(len(nums)):
            counts[nums[i]] += 1
        #now we need to build the bucket sort array
        for num, count in counts.items():
            bucket_sort[count].append(num)
        #iterate backwards through bucket sort array so long as res isnt equal to k
        res = []
        for i in range(len(bucket_sort) - 1, -1, -1):
            #iterate backwards through bucket sort
            for num in bucket_sort[i]:
                res.append(num)
            if len(res) == k:
                return res






        