class MinStack:

    def __init__(self):
        self.stack = []
        self.min_so_far = []

    def push(self, val: int) -> None:
        current_min = val if not self.stack else min(val, self.min_so_far[-1])
        self.stack.append(val)
        self.min_so_far.append(current_min)

    def pop(self) -> None:
        self.stack.pop()
        self.min_so_far.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_so_far[-1]