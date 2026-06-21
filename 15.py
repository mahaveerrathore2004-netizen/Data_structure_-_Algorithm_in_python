#Hashing

#Hashing using Chaining (Linked List)

"""
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size


    def insert(self, key):
        index = self.hash_function(key)
        self.table[index].append(key)
        print(f"{key} inserted at index {index}")

    def search(self, key):
        index = self.hash_function(key)
        if key in self.table[index]:
            print(f"{key} found at index {index}")
            return True
        else:
            print(f"{key} not found")
            return False

    def delete(self, key):
        index = self.hash_function(key)
        if key in self.table[index]:
            self.table[index].remove(key)
            print(f"{key} deleted from index {index}")
        else:
            print(f"{key} not found, cannot delete")

    def display(self):
        print("\nHash Table:")
        for i in range(self.size):
            print(f"Index {i} : {self.table[i]}")

ht = HashTable(10)

ht.insert(10)
ht.insert(20)
ht.insert(15)
ht.insert(25)
ht.insert(35)

ht.display()

ht.search(15)
ht.search(40)

ht.delete(20)
ht.display()
"""

#Hashing using Linear Probing (Open Addressing)

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return key % self.size

    def insert(self, key):
        index = self.hash_function(key)
        while self.table[index] is not None:
            index = (index + 1) % self.size
        self.table[index] = key
        print(f"{key} inserted at index {index}")

    def search(self, key):
        index = self.hash_function(key)
        start = index
        while self.table[index] is not None:
            if self.table[index] == key:
                print(f"{key} found at index {index}")
                return True
            index = (index + 1) % self.size
            if index == start:
                break
        print(f"{key} not found")
        return False

    def delete(self, key):
        index = self.hash_function(key)
        start = index
        while self.table[index] is not None:
            if self.table[index] == key:
                self.table[index] = None
                print(f"{key} deleted")
                return
            index = (index + 1) % self.size
            if index == start:
                break
        print(f"{key} not found")

    def display(self):
        print("\nHash Table:")
        for i in range(self.size):
            print(f"Index {i} : {self.table[i]}")

ht = HashTable(10)
ht.insert(10)
ht.insert(20)
ht.insert(15)
ht.insert(25)
ht.display()
ht.search(25)
ht.delete(20)
ht.display()