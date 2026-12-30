class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
            n cars traveling to the same destination on a one-lane highway

            2 arrays of integers:
            position and speed both length n
            position[i] = pos of ith car
            spped[i] = speed of the ith car in MPH

            destination is at position target miles
            car cannto pass another car haead of it
            it can only catch up to another car and drive at same speed

            reutrn the number of different car fleets 
            target = 10, position = [1,4], speed = [3,2]

            1 ----4----7----10
                  4--6--8--10
                  1 car fleet merge at the destination
            time = target - pos / speed
            if the car behind has an arrival time <= to car ahead it will catch ip and form a fleet
            

            


        '''
        pair = [[p, s] for p, s in zip(position, speed)]
        stack = []
        for p, s in sorted(pair)[::-1]:
            time = (target - p) / s
            stack.append(time)
            #calculate the time for each psoiton and speed pair then append time to stack
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                #if there are ATLEAST 2 fleets and the arrival time for the fleet behind is less than the first car merge them
                #pop the
                stack.pop()
        return len(stack)
            
        