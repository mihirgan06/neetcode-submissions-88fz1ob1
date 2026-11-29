class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
            Given: array of integers temperatures
            temperatures[i] = daily temepratures ont he ith day
            return an array result --: number of days after the ith day before a warmer temperature appears on a future day
            if no day in the future that day is 0

            temperatures = [30,38,30,36,35,40,28]
            observation: the numebr of days correspond to the indices
            ie 30 --> index 0 day 0
            when we see 38 we compute the difference in indices

            iterate through temperatures


            have the stack hold indices correspoindign to days
            this can jsut be an easy o(1) lookip pnly append the index to stack if the temperature is larger
            then compute the difference and append to result
            initialize result as all 0s


        '''

        stack = []
        result = [0] * len(temperatures)
        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                #pop the previous temperature which is the highest weve seen thus far
                prev = stack.pop()
                result[prev] = i - prev
                
            stack.append(i)
        return result
                

