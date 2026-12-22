class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pair = {
            ")":"(",
            "}":"{",
            "]":"["
        }
        o = set()
        o.add("(")
        o.add("{")
        o.add("[")
        for i in s:
            if i in o:
                stack.append(i)
            
            else:
                if not stack or stack[-1]!=pair[i]:
                    return False
                
                stack.pop()

        if len(stack)==0:
            return True
        
        return False