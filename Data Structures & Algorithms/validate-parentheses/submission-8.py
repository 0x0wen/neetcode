class Solution:
    def isValid(self, s: str) -> bool:
        keys = ['(', '{', '[']
        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        stack = []
        for c in s:
            print(stack)
            if c in keys:
                stack.append(c)
            elif c in pairs:
                if len(stack) == 0:
                    return False
                temp = stack.pop() 
                if temp != pairs[c]:
                    return False
        return len(stack) == 0        