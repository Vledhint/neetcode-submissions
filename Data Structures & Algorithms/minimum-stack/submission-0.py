class MinStack:

    def __init__(self):
        self.stack = []
        self.orderStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.orderStack.append(val)

    def pop(self) -> None:
        # print(f"Stack antes: {self.stack}")
        elem = self.stack.pop()
        print(f"Elem removed: {elem}")
        self.orderStack.remove(elem)
        
    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        self.orderStack.sort()

        return self.orderStack[0]
        
