class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minstack)==0:
            self.minstack.append(val)
        else:
            if val <= self.minstack[-1]:
                self.minstack.append(val)
            else:
                self.minstack.append(self.minstack[-1])

    def pop(self) -> None:

        if len(self.stack) == 0:
            return
        else:
            a = self.stack.pop()
            b = self.minstack.pop()
            

    def top(self) -> int:
        top_value = self.stack[-1]
        return top_value

    def getMin(self) -> int:
        smallest_value = self.minstack[-1]
        return smallest_value 