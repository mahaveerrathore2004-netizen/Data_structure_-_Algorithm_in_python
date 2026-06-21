# Deque

#Deque Implementation using list
"""
class Deque:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == []
    def insert_front(self, data):
        self.items.insert(0, data)
    def insert_rear(self, data):
        self.items.append(data)
    def delete_front(self):
        if self.is_empty():
            return IndexError("Deque is empty")
        else:
            self.items.pop(0)
    def delete_rear(self):
        if self.is_empty():
            return IndexError("Deque is empty")
        else:
            self.items.pop()
    def get_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        else:
            return self.items[0]
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        else:
            return self.items[-1]
    def size(self):
        return len(self.items)
d1 = Deque()
d1.insert_front(10)
d1.insert_front(20)
d1.insert_rear(30)
d1.insert_rear(40)
print("Size of Deque is:", d1.size())
d1.delete_front()
d1.delete_rear()
print("Size of Deque is:", d1.size())
"""

#Deque using Doubly Linked List

class Node:
    def __init__(self, item = None, prev = None, next = None):
        self.prev = prev
        self.item = item
        self.next = next
class Deque:
    def __init__(self):
        self.front = None
        self.rear = None
        self.item_count = 0
    def is_empty(self):
        return self.front == None
    def insert_front(self, data):
        n = Node(data, None, self.front)
        if self.is_empty():
            self.rear = n
        else:
            self.front.prev = n
        self.front = n

    def insert_rear(self, data):
        n = Node(data, self.rear, None)
        if self.is_empty():
            self.front = n
        else:
            self.rear.next = n
        self.rear = n
        self.item_count += 1
    def delete_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        if self.front == self.rear:
            self.front = None
            self.rear = None
        else:
            self.front = self.front.next
            self.front.prev = None
        self.item_count -= 1
    def delete_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        if self.front == self.rear:
            self.front = None
            self.rear = None
        else:
            self.rear = self.rear.prev
            self.rear.next = None
        self.item_count -= 1
    def get_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        return self.front.item
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        return self.rear.item
    def size(self):
        return self.item_count
d1 = Deque()
d1.insert_front(10)
d1.insert_front(20)
d1.insert_rear(30)
d1.insert_rear(40)
print("Size of Deque is:", d1.size())