class MinStack:
    def __init__(self):
        self.stack = []
        self.minimum = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minimum and self.minimum[-1] > val:
            self.minimum.append(val)
        elif not self.minimum:
            self.minimum.append(val)
        else:
            self.minimum.append(self.minimum[-1])

        

    def pop(self) -> None:
        self.stack.pop()
        self.minimum.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minimum[-1]
