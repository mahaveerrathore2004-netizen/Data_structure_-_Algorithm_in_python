# Circular Linked List

class Node:
    def __init__(self, item=None, next=None):
        self.item = item
        self.next = next

class CLL:
    def __init__(self, last=None):
        self.last = last

    def is_empty(self):
        return self.last is None

    def insert_at_empty(self, data):
        n = Node(data)
        n.next = n
        self.last = n

    def insert_at_start(self, data):
        n = Node(data)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n

    def insert_at_last(self, data):
        n = Node(data)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n
            self.last = n

    def search(self, data):
        if self.is_empty():
            return None
        temp = self.last.next
        while True:
            if temp.item == data:
                return temp
            temp = temp.next
            if temp == self.last.next:
                break
        return None

    def insert_after(self, temp, data):
        if temp is not None:
            n = Node(data, temp.next)
            temp.next = n
            if temp == self.last:
                self.last = n

    def print_list(self):
        if not self.is_empty():
            temp = self.last.next
            while True:
                print(temp.item, end=" ")
                temp = temp.next
                if temp == self.last.next:
                    break
            print()

    def delete_first(self):
        if not self.is_empty():
            if self.last.next == self.last:
                self.last = None
            else:
                self.last.next = self.last.next.next

    def delete_last(self):
        if not self.is_empty():
            if self.last.next == self.last:
                self.last = None
            else:
                temp = self.last.next
                while temp.next != self.last:
                    temp = temp.next
                temp.next = self.last.next
                self.last = temp

    def delete_item(self, data):
        if self.is_empty():
            return

        curr = self.last.next
        prev = self.last

        while True:
            if curr.item == data:
                if curr == self.last:
                    self.last = prev
                if curr == self.last.next:
                    self.last.next = curr.next
                prev.next = curr.next
                return
            prev = curr
            curr = curr.next
            if curr == self.last.next:
                break

    def __iter__(self):
        if self.last is None:
            return CLLIterator(None)
        else:
            return CLLIterator(self.last.next)

class CLLIterator:
    def __init__(self, start):
        self.current = start
        self.start = start
        self.first = True

    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration

        if not self.first and self.current == self.start:
            raise StopIteration

        self.first = False
        data = self.current.item
        self.current = self.current.next
        return data

cll = CLL()
cll.insert_at_start(10)
cll.insert_at_start(20)
cll.insert_at_last(30)
cll.insert_at_last(40)
cll.insert_after(cll.search(10), 15)

for x in cll:
    print(x, end=' ')
print()
 