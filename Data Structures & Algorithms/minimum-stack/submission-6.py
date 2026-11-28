class MinStack:
    '''
        Minstack --> initializes stack object
        stack can be held as an array
        the "hard" method here is min stack
        hold an additional stack that only holds the min values so when we pop the value thats the min value encountered thus far
    '''

    def __init__(self):
        self.stack = []
        self.minstack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minstack) == 0:
            self.minstack.append(val)
        else:
            self.minstack.append(min(val, self.minstack[-1]))
        

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minstack[-1]
        
