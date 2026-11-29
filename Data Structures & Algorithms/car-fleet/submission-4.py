class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
            n cars traveling to same destination on a one lane highway

            position[i] is the position of the ith car\
            speed[i] is the speed of the ith car
            destination is at positon target miles

            car should not pass another car ahead of it, it only catches up to another car then drives at same speed

            target = 10, position = [1,4], speed = [3,2]


            car array is a zip of the position and speed

            zip together speed and position
            

            arrival time is target - pos // speed

            we remove the car behindif they mergee

        '''

        pair = [[p, s] for p, s in zip(position, speed)]
        #pair is a zip of position and speed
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
            


        