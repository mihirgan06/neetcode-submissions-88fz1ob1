class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
            Given: array of integers temperatures
            temperatures[i] =-> daily temp on the ith day
            result where result[i] = number of days after the ith day before a warmer temperature appears on a future day
            if there is no day in the future where a warmer temp will appear for the ith day set result[i] to 0
            
            temperatures = [30,38,30,36,35,40,28]
            [1,4,1,2,1,0,0]
            day 0 --> 30 
            res 0 --> 1
            day 1 --> 38
            day 2 --> 30
            day 3 --> 36
            day 4 --> 35
            day 5 --> 40
            res 1 --> 4
            res 2 --> 1
            res 3 --> 2
            res 4 --> 1 
            res 5 --> 0
            res 6 --> 0
            temperatures = [22,21,20]
            stack could store indices for temperatures
            stack store indices for higher temperatures


            [0, 0, 0]
            all descending


            monotonic decreasing stack
            we want to pip fron the stack
            whenever we encounter a temp thats > than the top of the stack
            keep popping so long as our stack maintains that monotonic dec order


        '''
        res = [0] * len(temperatures)
        #each cell of res corresponds to the number of days it took to find a larger temp
        stack = [] #store indices

        for i, temperature in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temperatures[i]:

                prev = stack.pop()
                res[prev] = i - prev

            stack.append(i)
        return res
        
            
            


