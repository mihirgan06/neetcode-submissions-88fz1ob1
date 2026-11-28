class Solution:
    def isValid(self, s: str) -> bool:
        '''
            given: string s consisting of (), {}, []
            input is valid iff
            1. every open bracket is closed by same type of close bracket
            2. open brackets are closed in the correct order
            3. every clost barcket has an open bracket of the same type


            we can first check if theres an even length string
            if not return false instantly
            hold a stack for verification
            o(1) popping
            iterate through the string
            only push open brackjets into the stack
            stack is LIFo
            ie whatever we pop from the stack the closing bracket has to match that

        '''
        if len(s) % 2 != 0:
            return False
        stack = []

        for ch in s:
            #push in the opening brackets into stack

            if ch in "({[":
                stack.append(ch)
            else:
                if not stack:
                    return False
                val = stack.pop()
                if val == "(" and ch != ")":
                    return False
                elif val == "{" and ch != "}":
                    return False
                elif val == "[" and ch != "]":
                    return False
        return len(stack) == 0

