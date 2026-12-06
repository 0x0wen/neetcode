class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        total = 0
        for t in tokens:
            if self.is_number(t):
                stack.append(int(t))
            else:
                secondnum = stack.pop()
                firstnum = stack.pop()
                if t == '+':
                    total = firstnum + secondnum
                elif t == '-':
                    total = firstnum - secondnum
                elif t == '*':
                    total = firstnum * secondnum
                elif t == '/':
                    total = int(float(firstnum) / secondnum)
                stack.append(total)
        return stack.pop()

    def is_number(self, s):
        try:
            float(s)
            return True
        except ValueError:
            return False