import sys
class MinStack:

    def __init__(self):
        self.stack = []
        self.min = sys.maxsize

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.stack) == 0:
            self.min = val
        elif val < self.min:
            self.min = val

    def pop(self) -> None:
        if len(self.stack) > 0:
            temp = self.stack[-1]
            self.stack = self.stack[:-1]
            self.min = min(self.stack) if len(self.stack) > 0 else sys.maxsize

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min
