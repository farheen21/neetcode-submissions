class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for ch in s:
            if ch in '({[':
                stack.append(ch)
                continue

            else:
                if not stack:
                    return False

            c = stack[-1]

            if c == '(' and ch == ')':
                stack.pop()
            elif c == '{' and ch == '}':
                stack.pop()
            elif c == '[' and ch == ']':
                stack.pop()

            else:
                return False

        return not stack

            
             
        