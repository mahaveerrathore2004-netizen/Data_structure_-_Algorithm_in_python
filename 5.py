#Stack
#stack using list
"""
class Stack:
    def __init__(self):
        self.items = []
    def is_empty(self):
        len(self.items) == 0
    def push(self, data):
        self.items.append(data)
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            raise IndexError("Stack is empty")
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            raise IndexError("Stack is empty")
    def size(self):
        return len(self.items)
s1 = Stack()
s1.push(10)
s1.push(20)
s1.push(30)
print("Top element is", s1.peek())
print("Removed element is", s1.pop())
print("Top element is", s1.peek())
print()            
"""

#Stack extending list
"""
class Stack(list):
    def is_empty(self):
        return len(self) == 0
    
    def push(self, data):
        self.append(data)
    
    def pop(self):
        if not self.is_empty():
            return super().pop()
        else:
            raise IndexError("Stack is empty")
    
    def peek(self):
        if not self.is_empty():
            return self[-1]
        else:
            raise IndexError("Stack is empty")
    
    def size(self):
        return len(self)
    
    def insert(self, index, data):
        raise AttributeError("No attribute 'insert' in Stack class")
    

s1 = Stack()
s1.push(10)
s1.push(20)
s1.push(30)
print("Top element is", s1.peek())
"""

#Stack using Linked List Concept
"""
class Node:
    def __init__(self, item=None, next=None):
        self.item = item
        self.next = next
class Stack:
    def __init__(self):
        self.top = None
        self.item_count = 0
    def is_empty(self):
        return self.top == None
    def push(self, data):
        n = Node(data, self.top)
        self.top = n
        self.item_count += 1
    def pop(self):
        if not self.is_empty():
            data = self.top.item
            self.top = self.top.next
            self.item_count -= 1
            return data
        else:
            raise IndexError("Stack is empty")
    def peek(self):
        if not self.is_empty():
            return self.top.item
        else:
            raise self.is_empty()
    def size(self):
        return self.item_count
s1 = Stack()
s1.push(10)
s1.push(20)
s1.push(30)
print("Total element in the stack", s1.peek())
print("Top element on the stack", s1.peek())
print("Poped element is", s1.pop())
print("Tptal element in the stack", s1.size())
print("Top element on the stack", s1.peek())
print()
"""
