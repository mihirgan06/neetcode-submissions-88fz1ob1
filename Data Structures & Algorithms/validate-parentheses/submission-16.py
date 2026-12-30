class Solution:
    def isValid(self, s: str) -> bool:

        '''
            Given string s with (, ), {, }, [, ]
            input string s is only vlaid if
            stack 
            1. push in all the open parentheses
            2. encounter close par --> we coan compare the top of the stack pop to make sure it matches
            
        '''
        stack = []
        if len(s) % 2 == 1:
            return False
        for ch in s:
            if ch in "([{":
                stack.append(ch)
            
            else:
                #encounter the closing par
                if not stack:
                    #if we have only closing par
                    return False
                val = stack.pop()
                if val != "(" and ch == ")":
                    return False
                if val != "[" and ch == "]":
                    return False
                if val != "{" and ch == "}":
                    return False 
        return len(stack) == 0   







        