class MinStack:

    def __init__(self):
        self.stack = []
        self.min = None

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.stack) == 0:
            self.min = val
        else:
            self.min = min(self.stack)

    def pop(self) -> None:
        if len(self.stack) > 0:
            temp = self.stack[-1]
            self.stack = self.stack[:-1]
            self.min = min(self.stack) if len(self.stack) > 0 else None

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min
