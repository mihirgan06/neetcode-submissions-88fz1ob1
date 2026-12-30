class MinStack:
    '''
        Stack class with push, pop, top, getMin operations
        Mins tack initializes the stack object
        push --> pushes the element val onto the stack
        pop --> removes the element on top of the stack
        top --> gets the top element of the stack
        getMin --> retreives the min element in the stack
        we only really have access ot the top


        getMin should return the top of the stack
        pop
        push should append to the main stack unconditionally
        and append to the min stack if its smaller than the top of minstack
    '''

    def __init__(self):
        self.stack = []
        self.minStack = []

        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minStack) == 0:
            self.minStack.append(val)
        elif val < self.minStack[-1]:
            self.minStack.append(val)
        else:
            self.minStack.append(self.minStack[-1])

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()
    
        

    def top(self) -> int:
        return self.stack[-1]

        

    def getMin(self) -> int:
        if self.minStack:
            return self.minStack[-1]
        
