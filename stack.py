class MyStack:
    def __init__(self):
        self.Top = -1
        self.Stack = []
    def push(self,value):
        self.Top+=1
        self.Stack.append(value)
    def pop(self):
        if self.Top <0:
            print("No value to pop")
            return
        self.Top -=1
        self.Stack.pop()
    def peek(self):
        if self.Top<0:
            print("No value to peek")
            return
        print(self.Stack[self.Top])
    def find(self,value):
        if self.Top <0:
            print("No value to find")
            return
        for i in range (self.Top,-1,-1):
            if self.Stack[i]==value:
                print(f"{value} found")
                return
        print(f"{value} not found")

    
    
    