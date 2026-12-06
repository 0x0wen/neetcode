import sys
class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        if len(self.stack) == 0:
            self.minstack.append(val)
        else:
            self.minstack.append(min(self.minstack[-1], val))
        self.stack.append(val)

    def pop(self) -> None:
        if len(self.stack) > 0:
            temp = self.stack[-1]
            self.stack = self.stack[:-1]
            self.minstack = self.minstack[:-1]

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
