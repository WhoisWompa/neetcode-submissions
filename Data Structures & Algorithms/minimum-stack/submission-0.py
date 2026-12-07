class MinStack:

    def __init__(self):
        self.minstack = []

    def push(self, val: int) -> None:
        return self.minstack.append(val)

    def pop(self) -> None:
        if len(self.minstack) == 0:
            return
        else:
            a = self.minstack.pop()
            return

    def top(self) -> int:
        top_value = self.minstack[-1]
        return top_value

    def getMin(self) -> int:
        smallest_value = min(self.minstack)
        return smallest_value 