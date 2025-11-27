"""from collections import deque

data = deque()
data.append("Sowmi")
element = data.popleft()
print(element,data)*/"""
# Custom class for stack

class Stack:
    def __init__(self):
        self._data = []
   #push() 
    def push(self,data):
        self._data.append(data)
  #pop()
    def pop(self):
        return self._data.pop()
    
  #peek()
    def peek(self):
        return self._data[len(self._data)-1]
    
stack = Stack()
stack.push(10)
print(stack.peek())
test = stack.pop()
print(test)